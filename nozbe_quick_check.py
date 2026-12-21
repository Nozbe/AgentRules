#!/usr/bin/env python3
"""Quick check for a scheduled Nozbe agent run (nozbe.md rule 7.8), without a model.

Usage: python3 nozbe_quick_check.py <repository path> [--mcp-url URL]
       python3 nozbe_quick_check.py --version

Reads the repository's AGENTS.md (the Nozbe section that setup.md step 6
writes) and asks the local Nozbe MCP server, read-only, for:
  - open tasks delegated to the agent in the repository's projects (every
    "Project:" line in AGENTS.md; the first is the home project), except the
    Agent task, plus tasks outside them whose agent comments link to one of
    them (rule 2.3),
    leaving out tasks whose due date is still ahead (rule 5.6) and finished
    tasks with a due date: the agent's review checklist (a pinned comment, or
    one with checkboxes) is there and the last comment is the agent's (rule 3.2);
  - comments mentioning the agent on those tasks that the agent hasn't
    answered yet (no later comment by the agent on the same task), also on
    tasks due later.

Prints exactly one of:
  NO WORK
  WORK
  task <id>: delegated | mention in comment <id>   (one line per task)
  NOZBE UNREACHABLE: <reason>                       (exit code 2)

The MCP server comes from, in this order:
  1. --mcp-url, or the NOZBE_MCP_URL environment variable, with headers from
     NOZBE_MCP_HEADERS (a JSON object, e.g. {"Authorization": "Bearer ..."});
  2. the "nozbe-local" server in Claude Code's config: ~/.claude.json for the
     repository (local scope), the repository's .mcp.json (project scope),
     then ~/.claude.json (user scope).
The token is read at run time and never printed.

Stdlib only, Python 3.9+. Source: https://github.com/Nozbe/AgentRules
"""
import argparse
import datetime as dt
import json
import os
import re
import sys
import urllib.request

SCRIPT_VERSION = "1.3.0"
SERVER_NAME = "nozbe-local"


def fail(msg):
    print(f"NOZBE UNREACHABLE: {msg}")
    sys.exit(2)


# These patterns must match the Nozbe section that setup.md step 6 (and
# step 10, for the Agent task) writes, in English and in Polish
# (setup.pl.md). Change them together with that template.
AGENT_RE = re.compile(
    r"^- Agent: @(\S+) \((?:user ID|identyfikator użytkownika): \w+, "
    r"(?:team member ID|identyfikator członka zespołu): (\w+)\)", re.M)
PROJECT_RE = re.compile(r"^- (?:Project|Projekt): .*?/projects/(\w+)\)", re.M)
AGENT_TASK_RE = re.compile(r"^- \*\*(?:Agent task|Zadanie Agent):\*\*.*?/task_id/(\w+)\)", re.M)


def read_setup(repo):
    try:
        with open(os.path.join(repo, "AGENTS.md"), encoding="utf-8") as f:
            text = f.read()
    except OSError as e:
        fail(f"cannot read AGENTS.md ({e.strerror})")
    # Read only the "## Nozbe" section, so other lines in AGENTS.md (or the
    # rules pasted after it) can't be mistaken for the setup.
    section = re.search(r"^## Nozbe[ \t]*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    if section:
        text = section.group(1)
    agent, projects, agent_task = AGENT_RE.search(text), PROJECT_RE.findall(text), AGENT_TASK_RE.search(text)
    if not agent or not projects:
        fail("AGENTS.md has no Nozbe agent or project (see setup.md step 6)")
    return {
        "username": agent.group(1),
        "agent_id": agent.group(2),
        "project_ids": projects,  # the first is the home project
        "agent_task_id": agent_task.group(1) if agent_task else None,
    }


CHECKBOX_RE = re.compile(r"\[[ xX]\]")


def due_later(t, now):
    """The task's due date is still ahead (rule 5.6): a time not reached yet,
    or an all-day date after today, in this computer's time zone."""
    due = t.get("due_at")
    if due is None or due == "":
        return False
    try:
        if isinstance(due, (int, float)):
            due = dt.datetime.fromtimestamp(due / 1000, dt.timezone.utc)
        else:
            due = dt.datetime.fromisoformat(str(due).replace("Z", "+00:00"))
            if due.tzinfo is None:
                due = due.replace(tzinfo=dt.timezone.utc)
    except (ValueError, OverflowError, OSError):
        return False  # a date we can't read doesn't hold the task back
    if t.get("is_all_day"):
        # Nozbe stores an all-day date at midnight, in UTC or in the local
        # time zone of whoever set it (e.g. 23:00 UTC the day before), so take
        # the nearest UTC midnight as the day.
        day = (due.astimezone(dt.timezone.utc) + dt.timedelta(hours=12)).date()
        return day > now.astimezone().date()
    return due > now


def load_json(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def find_server(repo, url_override):
    """Return (url, headers). Headers from Claude Code's config are only used
    with the URL from the same entry, so a token never goes to another URL."""
    url = url_override or os.environ.get("NOZBE_MCP_URL")
    if url:
        try:
            headers = json.loads(os.environ.get("NOZBE_MCP_HEADERS") or "{}")
        except ValueError:
            fail("NOZBE_MCP_HEADERS is not valid JSON")
        if not isinstance(headers, dict):
            fail("NOZBE_MCP_HEADERS must be a JSON object")
        return url, headers
    repo = os.path.abspath(repo)
    claude = load_json(os.path.expanduser("~/.claude.json"))
    scopes = [
        claude.get("projects", {}).get(repo, {}).get("mcpServers", {}),
        load_json(os.path.join(repo, ".mcp.json")).get("mcpServers", {}),
        claude.get("mcpServers", {}),
    ]
    for servers in scopes:
        srv = servers.get(SERVER_NAME) if isinstance(servers, dict) else None
        if isinstance(srv, dict) and srv.get("url"):
            return srv["url"], srv.get("headers") or {}
    fail(f"no {SERVER_NAME} MCP server configured for this repository (or set NOZBE_MCP_URL)")


class Mcp:
    def __init__(self, url, headers):
        self.url = url
        self.headers = {
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            **headers,
        }
        self.session = None
        self.next_id = 1
        self.rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {},
                                "clientInfo": {"name": "nozbe-quick-check", "version": SCRIPT_VERSION}})
        self.rpc("notifications/initialized", notify=True)

    def rpc(self, method, params=None, notify=False):
        body = {"jsonrpc": "2.0", "method": method}
        if params is not None:
            body["params"] = params
        if not notify:
            body["id"] = self.next_id
            self.next_id += 1
        headers = dict(self.headers)
        if self.session:
            headers["Mcp-Session-Id"] = self.session
        try:
            req = urllib.request.Request(self.url, json.dumps(body).encode(), headers)
            with urllib.request.urlopen(req, timeout=20) as r:
                self.session = r.headers.get("Mcp-Session-Id") or self.session
                text = r.read().decode()
        except Exception as e:  # bad URL, connection refused, timeout, HTTP error
            fail(f"{type(e).__name__}: {e}")
        if notify:
            return None
        if not text.lstrip().startswith("{"):  # SSE: take the last data line
            data = [line[5:] for line in text.splitlines() if line.startswith("data:")]
            text = data[-1] if data else ""
        try:
            msg = json.loads(text)
        except ValueError:
            fail(f"{method}: unexpected response from the MCP server")
        if "error" in msg:
            fail(f"{method}: {msg['error'].get('message')}")
        return msg["result"]

    def call(self, tool, optional=False, **args):
        res = self.rpc("tools/call", {"name": tool, "arguments": args})
        if res.get("isError"):
            if optional:
                return None
            fail(f"{tool}: {res['content'][0].get('text', '')[:200]}")
        return json.loads(res["content"][0]["text"])


def main():
    p = argparse.ArgumentParser(
        description="Quick check for a scheduled Nozbe agent run (nozbe.md rule 7.8).")
    p.add_argument("repo", nargs="?", help="path to the repository with the Nozbe section in AGENTS.md")
    p.add_argument("--mcp-url", help="Nozbe MCP server URL (default: NOZBE_MCP_URL or Claude Code's config)")
    p.add_argument("--version", action="version", version=f"nozbe_quick_check {SCRIPT_VERSION}")
    a = p.parse_args()
    if not a.repo:
        p.error("the repository path is required")

    s = read_setup(a.repo)
    mcp = Mcp(*find_server(a.repo, a.mcp_url))
    agent, agent_task = s["agent_id"], s["agent_task_id"]
    projects = set(s["project_ids"])
    project_links = [f"/projects/{p}" for p in projects]
    task_cache, agent_comments = {}, {}

    def task(tid):
        if tid not in task_cache:
            # A task we can't read (another team, deleted) is not ours.
            task_cache[tid] = mcp.call("get_task", optional=True, task_id=tid) or {"id": tid}
        return task_cache[tid]

    def comments_by_agent(tid):
        if tid not in agent_comments:
            agent_comments[tid] = mcp.call("get_comments", task_id=tid, author_id=agent, limit=100)["comments"]
        return agent_comments[tid]

    def ours(t):
        """In one of the projects, or outside them but linked to one by the agent (rule 2.3)."""
        if t["id"] == agent_task:
            return False
        if t.get("project_id") in projects:
            return True
        return any(link in (c.get("body") or "")
                   for c in comments_by_agent(t["id"]) for link in project_links)

    now = dt.datetime.now(dt.timezone.utc)
    def finished(t):
        """Done and left delegated to the agent because it has a due date (rule 3.2)."""
        if not t.get("due_at"):
            return False
        if not any(c.get("is_pinned") or CHECKBOX_RE.search(c.get("body") or "")
                   for c in comments_by_agent(t["id"])):
            return False
        comments = mcp.call("get_comments", task_id=t["id"], limit=100)["comments"]
        last = max(comments, key=lambda c: c["created_at"], default=None)
        return last is not None and last.get("author_id") == agent

    work = {}
    delegated = mcp.call("get_tasks", responsible_id=agent, limit=1000)
    if delegated.get("has_more"):
        print("warning: more than 1000 tasks are delegated to the agent; some were not checked",
              file=sys.stderr)
    for t in delegated["tasks"]:
        task_cache[t["id"]] = t
        if not due_later(t, now) and ours(t) and not finished(t):
            work.setdefault(t["id"], []).append("delegated")

    # Nozbe stores a mention as plain "@Name" text; @all and groups never match.
    mention = re.compile(rf"@{re.escape(s['username'])}(?![\w.-])", re.I)
    for c in mcp.call("get_comments", query=f"@{s['username']}", limit=200)["comments"]:
        if c.get("author_id") == agent or not mention.search(c.get("body") or ""):
            continue
        tid = c["task_id"]
        if tid == agent_task or not ours(task(tid)):
            continue
        answered = any(a["created_at"] > c["created_at"] for a in comments_by_agent(tid))
        if not answered:
            work.setdefault(tid, []).append(f"mention in comment {c['id']}")

    if not work:
        print("NO WORK")
        return
    print("WORK")
    for tid, why in work.items():
        print(f"task {tid}: {', '.join(why)}")


if __name__ == "__main__":
    main()
