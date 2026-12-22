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
    one with checkboxes) is there and the last comment is the agent's, written
    after the current due date arrived (rule 3.2);
  - comments mentioning the agent on those tasks that the agent hasn't
    answered yet (no later comment by the agent on the same task), also on
    tasks due later.

Prints exactly one of:
  NO WORK
  WORK
  task <id>: delegated | mention in comment <id>   (one line per task)
  task <id>: check failed (<reason>)                (a task it couldn't check)
  check failed: <reason>                            (the whole check failed)
  NOZBE UNREACHABLE: <reason>                       (exit code 2)

Anything the script can't read or check (AGENTS.md, a response, a date, an
error) counts as work, so the run looks into it instead of skipping it
silently, and reports it in the "Quick check failed" task (rule 7.8). Once
that task's last comment is the agent's and already has every "check failed"
line, those lines are left out, so the same error is reported once, until it
changes or someone replies. Only a Nozbe MCP server it can't connect to, or
none configured, is NOZBE UNREACHABLE: a run couldn't do anything then either.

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

SCRIPT_VERSION = "1.4.2"
SERVER_NAME = "nozbe-local"


def fail(msg):
    """Nozbe can't be reached at all: no run can do anything about it."""
    print(f"NOZBE UNREACHABLE: {msg}")
    sys.exit(2)


class CheckError(Exception):
    """Something the check couldn't read: reported as work (see the top)."""


def describe(e):
    text = " ".join(f"{type(e).__name__}: {e}".split())
    return text[:200]


# These patterns must match the Nozbe section that setup.md step 6 (and
# step 10, for the Agent task) writes, in English and in Polish
# (setup.pl.md). Change them together with that template.
DIRECTOR_RE = re.compile(
    r"^- (?:Director|Dyrektor): @\S+ \((?:user ID|identyfikator użytkownika): \w+, "
    r"(?:team member ID|identyfikator członka zespołu): (\w+)\)", re.M)
AGENT_RE = re.compile(
    r"^- Agent: @(\S+) \((?:user ID|identyfikator użytkownika): \w+, "
    r"(?:team member ID|identyfikator członka zespołu): (\w+)\)", re.M)
PROJECT_RE = re.compile(r"^- (?:Project|Projekt): .*?/projects/(\w+)\)", re.M)
AGENT_TASK_RE = re.compile(r"^- \*\*(?:Agent task|Zadanie Agent):\*\*.*?/task_id/(\w+)\)", re.M)


def read_setup(repo):
    """Return (setup, error). With an error, setup still has whatever could be
    read, so already_reported can look for an earlier report. The error names
    the file's full path, so repositories with the same error don't get mixed up."""
    path = os.path.join(os.path.abspath(repo), "AGENTS.md")
    text, error = "", None
    try:
        with open(path, encoding="utf-8") as f:
            text = f.read()
    except (OSError, ValueError) as e:  # ValueError: not UTF-8
        error = f"cannot read {path} ({getattr(e, 'strerror', None) or type(e).__name__})"
    # Read only the "## Nozbe" section, so other lines in AGENTS.md (or the
    # rules pasted after it) can't be mistaken for the setup.
    section = re.search(r"^## Nozbe[ \t]*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    if section:
        text = section.group(1)
    agent, projects, agent_task = AGENT_RE.search(text), PROJECT_RE.findall(text), AGENT_TASK_RE.search(text)
    director = DIRECTOR_RE.search(text)
    if not error and (not agent or not projects):
        error = f"{path} has no Nozbe agent or project (see setup.md step 6)"
    return {
        "username": agent.group(1) if agent else None,
        "agent_id": agent.group(2) if agent else None,
        "project_ids": projects,  # the first is the home project
        "agent_task_id": agent_task.group(1) if agent_task else None,
        "director_id": director.group(1) if director else None,
    }, error


CHECKBOX_RE = re.compile(r"\[[ xX]\]")


def parse_time(value):
    """An ISO 8601 string or epoch milliseconds as an aware datetime, or None
    if there's no value. A value we can't read raises CheckError."""
    if value is None or value == "":
        return None
    try:
        if isinstance(value, (int, float)):
            return dt.datetime.fromtimestamp(value / 1000, dt.timezone.utc)
        when = dt.datetime.fromisoformat(str(value).replace("Z", "+00:00"))
        return when if when.tzinfo else when.replace(tzinfo=dt.timezone.utc)
    except (ValueError, OverflowError, OSError):
        raise CheckError(f"unreadable date {value!r}")


def due_start(t):
    """When the task's due date arrives (rule 5.6): its time, or the start of
    an all-day date in this computer's time zone. None if there's no date."""
    due = parse_time(t.get("due_at"))
    if due is None or not t.get("is_all_day"):
        return due
    # Nozbe stores an all-day date at midnight, in UTC or in the local time
    # zone of whoever set it (e.g. 23:00 UTC the day before), so take the
    # nearest UTC midnight as the day.
    day = (due.astimezone(dt.timezone.utc) + dt.timedelta(hours=12)).date()
    return dt.datetime(day.year, day.month, day.day).astimezone()


def due_later(t, now):
    """The task's due date is still ahead (rule 5.6)."""
    start = due_start(t)
    return start is not None and start > now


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
            raise CheckError(f"{method}: unexpected response from the MCP server")
        if "error" in msg:
            raise CheckError(f"{method}: {msg['error'].get('message')}")
        return msg["result"]

    def call(self, tool, optional=False, **args):
        res = self.rpc("tools/call", {"name": tool, "arguments": args})
        if res.get("isError"):
            if optional:
                return None
            raise CheckError(f"{tool}: {res['content'][0].get('text', '')[:200]}")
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
    work, errors = {}, []
    s = mcp = None
    try:
        s, setup_error = read_setup(a.repo)
        if setup_error:
            errors.append(f"check failed: {setup_error}")
        mcp = Mcp(*find_server(a.repo, a.mcp_url))
    except Exception as e:  # anything unexpected: let the run look into it
        errors.append(f"check failed: {describe(e)}")
    if mcp:
        if not errors:
            work, errors = check(s, mcp)
        errors = list(dict.fromkeys(errors))  # each line once
        if errors:
            try:
                if already_reported(s, mcp, errors):
                    errors = []
            except Exception:
                pass  # can't tell: report them again
    if not work and not errors:
        print("NO WORK")
        return
    print("WORK")
    for tid, why in work.items():
        print(f"task {tid}: {', '.join(why)}")
    for line in errors:
        print(line)


ERROR_TASK = "Quick check failed"


def already_reported(s, mcp, errors):
    """The open "Quick check failed" task in the home project, delegated to
    the director, has the agent's comment last, with every error line in it
    (rule 7.8). Whatever AGENTS.md doesn't say (project, director) isn't
    checked, so an error in AGENTS.md itself is reported once too. Without the
    agent's ID, the last comment must be the signed-in user's: the local Nozbe
    server runs as the agent, so a reply quoting the error still counts as one."""
    filters = {}
    if s["project_ids"]:
        filters["project_id"] = s["project_ids"][0]
    if s["director_id"]:
        filters["responsible_id"] = s["director_id"]
    tasks = mcp.call("get_tasks", query=ERROR_TASK, limit=50, **filters)["tasks"]
    for t in tasks:
        if (t.get("name") or "").strip() != ERROR_TASK:
            continue
        comments = mcp.call("get_comments", task_id=t["id"], limit=100)["comments"]
        last = max(comments, key=lambda c: c["created_at"], default=None)
        if not last or not all(line in (last.get("body") or "") for line in errors):
            continue
        if s["agent_id"]:
            mine = last.get("author_id") == s["agent_id"]
        else:
            own = mcp.call("get_comments", task_id=t["id"], author_id="author", limit=100)["comments"]
            mine = any(c.get("id") == last.get("id") for c in own)
        if mine:
            return True
    return False


def check(s, mcp):
    """The work found, as ({task id: [reasons]}, [check failed lines])."""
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
        """Done and left delegated to the agent because it has a due date (rule 3.2),
        and not due again since: the agent's last comment came after the current
        due date arrived. A repeating task's next copy carries over the earlier
        comments, checklist included, so without this it would look finished."""
        start = due_start(t)
        if start is None:
            return False
        if not any(c.get("is_pinned") or CHECKBOX_RE.search(c.get("body") or "")
                   for c in comments_by_agent(t["id"])):
            return False
        comments = mcp.call("get_comments", task_id=t["id"], limit=100)["comments"]
        last = max(comments, key=lambda c: c["created_at"], default=None)
        if last is None or last.get("author_id") != agent:
            return False
        written = parse_time(last.get("created_at"))
        if written is None:
            raise CheckError(f"comment {last.get('id')} has no date")
        return written >= start

    work, errors = {}, []

    def check_delegated():
        delegated = mcp.call("get_tasks", responsible_id=agent, limit=1000)
        if delegated.get("has_more"):
            print("warning: more than 1000 tasks are delegated to the agent; some were not checked",
                  file=sys.stderr)
        for t in delegated["tasks"]:
            try:
                task_cache[t["id"]] = t
                if not due_later(t, now) and ours(t) and not finished(t):
                    work.setdefault(t["id"], []).append("delegated")
            except Exception as e:  # a task we can't check is work, not skipped
                errors.append(f"task {t.get('id', '?')}: check failed ({describe(e)})")

    def check_mentions():
        # Nozbe stores a mention as plain "@Name" text; @all and groups never match.
        mention = re.compile(rf"@{re.escape(s['username'])}(?![\w.-])", re.I)
        for c in mcp.call("get_comments", query=f"@{s['username']}", limit=200)["comments"]:
            if c.get("author_id") == agent or not mention.search(c.get("body") or ""):
                continue
            tid = c.get("task_id", "?")
            try:
                if tid == agent_task or not ours(task(tid)):
                    continue
                answered = any(a["created_at"] > c["created_at"] for a in comments_by_agent(tid))
                if not answered:
                    work.setdefault(tid, []).append(f"mention in comment {c['id']}")
            except Exception as e:  # a mention we can't check is work, not skipped
                errors.append(f"task {tid}: check failed ({describe(e)})")

    # Separately, so an error in one never hides the work the other finds.
    for part in (check_delegated, check_mentions):
        try:
            part()
        except Exception as e:
            errors.append(f"check failed: {describe(e)}")
    return work, errors


if __name__ == "__main__":
    main()
