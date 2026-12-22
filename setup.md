# Setting Up a Repository for Working with Nozbe

> **Source of truth.** This English file is the master version.
> `setup.pl.md` is translated from it — make every change here first, then regenerate the Polish file.

Use this prompt in a repository once Nozbe is connected over MCP. It checks Nozbe, asks me for what's missing and writes the result to the repository's AGENTS.md, so that `nozbe.md` knows which team, people and projects to use. AGENTS.md works with any AI agent; CLAUDE.md only imports it, so Claude Code reads it too.

## Steps

1. **Check the connection.** Confirm that you can reach Nozbe and see which account is signed in. If you can't, stop and tell me to connect Nozbe over MCP first.
2. **Agent.** The MCP connection must use the agent's account, not the director's. Show me the signed-in account and ask whether it's the agent. If it isn't, tell me to log out of the Nozbe desktop app, log in as the agent and refresh the MCP connection, then check again. Once I confirm the agent is signed in, take the agent's user ID from that account. Its team member ID comes in step 3.
3. **Team.** List the teams (workspaces) the agent belongs to and ask which one this repository works in. If there's only one, ask me to confirm it. Once the team is chosen, take the agent's team member ID in that team from the signed-in account.
4. **Director.** List the other members of that team and ask which one is me, the director.

   For both people, note their Nozbe username (the one written after "@" in a mention), their user ID (their account, the same in every team) and their team member ID in this team (Nozbe uses it for assignees and comment authors). If a username isn't shown, ask me for it.
5. **Project.** Find the repository's name (the name of its folder). Look in the team for a project with the same name.
   - If there is one, ask me to confirm it's the project for this repository.
   - If there isn't, propose creating it. Once I agree, create a project with the repository's name in the team, visible to the entire team.

   This is the home project. Then ask me whether the agent should also work in other projects of the team. For each one I name, find it in the team and ask me to confirm it.
6. **Write AGENTS.md.** Show me what you'll add, then add it to the repository's AGENTS.md once I agree (create the file if it doesn't exist):

   ```markdown
   ## Nozbe

   - Team: [team name] (ID: [team_id])
   - Director: @[username] (user ID: [user_id], team member ID: [team_member_id])
   - Agent: @[username] (user ID: [user_id], team member ID: [team_member_id])
   - Project: [project name] (https://nozbe.app/teams/[team_id]/projects/[project_id])
   ```

   For each further project from step 5, add another Project line after the first one, in the same form. The first Project line is the home project (nozbe.md rule 2.3).

   Keep these lines exactly in this form: the quick-check script (`nozbe_quick_check.py`, step 8) reads the director line, the agent line, every Project line and the Agent task line from step 10. If this template changes, change the script's patterns with it.

   Then make sure Claude Code reads AGENTS.md: if there's no CLAUDE.md, create one containing only `@AGENTS.md`. If CLAUDE.md exists but doesn't import AGENTS.md, add `@AGENTS.md` at its top.
7. **Rules.** Once the Nozbe setup is done, ask me how to add the rules, `nozbe.md` from https://github.com/Nozbe/AgentRules:
   - **Copy them.** Fetch `nozbe.md` from the repository and paste its contents into AGENTS.md.
   - **Reference them.** Add `@nozbe.md` to AGENTS.md. I'll copy `nozbe.md` into the repository myself.
8. **Scheduled check.** Ask me whether tasks delegated to the agent should run on their own (nozbe.md rule 5.5). If I say yes:
   - **Quick-check script.** Offer to install `nozbe_quick_check.py` from https://github.com/Nozbe/AgentRules. It does the quick check (nozbe.md rule 7.8) without a model, so a run with nothing to do costs less than half as much (measured in Claude Code: about 341K → 151K tokens per quiet run). It needs Python 3.9 or later. It reads the Nozbe MCP connection from Claude Code's config; for another AI app, the scheduled task sets `NOZBE_MCP_URL` and `NOZBE_MCP_HEADERS` instead (see the top of the script). If I agree, download it to a shared folder in my home folder, once per computer: it works the same with one repository or many, and if it's already there from another repository, reuse it.

     ```bash
     mkdir -p ~/.claude/scheduled-tasks && curl -fsSL https://raw.githubusercontent.com/Nozbe/AgentRules/main/nozbe_quick_check.py -o ~/.claude/scheduled-tasks/nozbe_quick_check.py
     ```

     If it's already there, compare `python3 [script path] --version` with `SCRIPT_VERSION` in the repository's copy and download it again only if it's older or prints no version (copies from before 1.0.0 don't know `--version`). Then run `python3 [script path] [repository path]` once, in this repository: it should print `NO WORK` or `WORK`, with no `check failed` line. If `python3` isn't available or it prints anything else (for example `NOZBE UNREACHABLE`, or `WORK` with a `check failed` line), tell me what it printed, don't use the script, and go on with the prompt without it. Below, `[script path]` is the script's full path (for example `/Users/[me]/.claude/scheduled-tasks/nozbe_quick_check.py`).
   - Create a scheduled task in Claude (or the AI app I use) on this computer named "[home project name]: work on tasks delegated to the agent", running every 15 minutes, around the clock (cron `*/15 * * * *`), with one of the prompts below: the first if the quick-check script is installed, the second otherwise. Fill in the repository's full path and the script path. If I give other hours, use those. Create it from this session, opened in the repository: the scheduled runs work in the folder of the session that creates the task, not in the path the prompt names, so that's where they read AGENTS.md and `.claude/settings.json`.
   - Add this line to the Nozbe section of AGENTS.md (with the last sentence only if the quick-check script is installed):

     ```markdown
     - **Scheduled check:** every 15 minutes, around the clock, on the director's computer (nozbe.md section 7). The quick check is done by `[script path]` (rule 7.8).
     ```
   - Add `.scheduled/` to the repository's `.gitignore` (create the file if needed). The lock file goes there (nozbe.md rule 7.2).
   - Unattended runs can't ask for approval, so they're refused any shell command that isn't allowed in advance. You can't change your own permissions, so give me a terminal command to run myself that creates the repository's `.claude/settings.json` (or my AI app's equivalent) with allow rules for the commands the runs need. Fill in the repository's full path, and add the project's build, test and upload commands, and any other commands its rules call for (rule 7.9), if it has any. Keep `Bash(python3 [script path]:*)` only if the quick-check script is installed. Leave out `git push` if this repository is never pushed without my consent. If `.claude/settings.json` already exists, show me the lines to add to its `allow` list instead. Once I've run it, commit the file like any other change.

     ```bash
     mkdir -p [repository path]/.claude && cat > [repository path]/.claude/settings.json <<'EOF'
     {
       "permissions": {
         "allow": [
           "Bash(git pull:*)",
           "Bash(git add:*)",
           "Bash(git commit:*)",
           "Bash(git push:*)",
           "Bash(rm [repository path]/.scheduled/running.lock)",
           "Bash(date:*)",
           "Bash(python3 [script path]:*)"
         ]
       }
     }
     EOF
     ```
   - Tell me that the check only runs while this computer is on and the app is open.

   Claude starts each scheduled run with a note to take write actions only when the task file asks for them, and to report instead when in doubt. So every scheduled prompt (here and in step 11) ends by naming those actions: without that line, runs held back pushes and build uploads that the repository's rules called for, and passed those limits on to their helpers.

   The scheduled task's prompt, with the quick-check script:

   ```markdown
   You are the scheduled check for this repository: [repository path].

   Your first tool call: run this with Bash. It does the quick check of nozbe.md rule 7.1 without loading any Nozbe tools (rule 7.8).

   python3 [script path] [repository path]

   - If it prints NO WORK or NOZBE UNREACHABLE: end the run right away, replying with that one line. Make no other tool call: no task list, no wrap-up, no Nozbe tools, no git, no lock.
   - If it prints WORK: do steps 2–6 of nozbe.md section 7, starting with the tasks it printed.

   This task file asks for every write action the repository's rules call for: Nozbe comments and task changes, commits, pushes, and anything else AGENTS.md or CLAUDE.md requires, such as builds or uploads. Follow those rules in full and add no limits of your own (nozbe.md rule 7.9).
   ```

   The scheduled task's prompt, without it:

   ```markdown
   You are the agent for this repository: [repository path]. Do one scheduled run as described in nozbe.md, section 7.

   This task file asks for every write action the repository's rules call for: Nozbe comments and task changes, commits, pushes, and anything else AGENTS.md or CLAUDE.md requires, such as builds or uploads. Follow those rules in full and add no limits of your own (nozbe.md rule 7.9).
   ```
9. **Project section (optional).** Ask me whether to add a "Documentation" section to the home project. If I say yes, create it if it doesn't exist yet.
10. **Agent task (optional).** Ask me whether to create a task named "Agent" in the "Documentation" section, where the team writes rules for the agent as comments (nozbe.md section 6). If I say yes:
    - Create the task in the "Documentation" section (create the section if it doesn't exist yet). Delegate it to the agent (nozbe.md rule 6.3). Once it's created, note its task ID: AGENTS.md refers to the task by its ID, so the link keeps working even if the task is renamed.
    - Add this line to the Nozbe section of AGENTS.md:

      ```markdown
      - **Agent task:** [Agent](https://nozbe.app/teams/[team_id]/task_id/[task_id]) (nozbe.md section 6).
      ```
11. **Cheaper checks (optional).** Only if step 8 set up a scheduled check. Most checks find nothing to do, so ask me whether to run them on a cheap model and hand the work to a helper on a stronger one (nozbe.md rule 7.7). If I say yes:
    - Ask which models to use. Suggest the cheapest for the check (for example Claude Haiku) and the strongest for the helper (for example Claude Opus).
    - Set the scheduled task's model to the check's model and replace its prompt with one of the prompts below: the first if step 8 installed the quick-check script, the second otherwise.
    - Change the scheduled check line in AGENTS.md to (with the last sentence only if the quick-check script is installed):

      ```markdown
      - **Scheduled check:** every 15 minutes, around the clock, on the director's computer, on [check model], with work handed to a helper on [helper model] (nozbe.md section 7, rule 7.7). The quick check is done by `[script path]` (rule 7.8).
      ```
    - Offer a test: delegate a task to the agent ("reply in a comment with the output of `date`"). After the next run, check that it has a plan, the reply, a pinned checklist, was delegated back to me, and that `.scheduled/` is empty. Then delegate a task that needs a small commit, and check that it was committed and pushed as the repository's rules say, and that the run's brief to the helper holds the brief from the prompt below, word for word, with nothing added.

    The scheduled task's prompt, with the quick-check script:

    ```markdown
    You are the scheduled check for this repository: [repository path].

    Your first tool call: run this with Bash. It does the quick check of nozbe.md rule 7.1 without loading any Nozbe tools (rule 7.8).

    python3 [script path] [repository path]

    - If it prints NO WORK or NOZBE UNREACHABLE: end the run right away, replying with that one line. Make no other tool call: no task list, no wrap-up, no Nozbe tools, no git, no lock.
    - If it prints WORK: start one helper (a subagent) on [helper model] as in nozbe.md rule 7.7, giving it the repository path and the task lines the script printed. It does steps 2–6 of section 7. Wait for it and end with its summary.

    What to tell the helper (copy this paragraph into its brief word for word, and add no limits, restrictions or "don't" rules of your own):
    "Follow every rule in the repository's AGENTS.md and CLAUDE.md (and the nozbe.md they include) exactly as written, including committing, pushing, and any builds or uploads they call for. They are your go-ahead for those actions (nozbe.md rule 7.9)."

    This task file asks for every write action the repository's rules call for: Nozbe comments and task changes, commits, pushes, and anything else AGENTS.md or CLAUDE.md requires, such as builds or uploads. Follow those rules in full and add no limits of your own (nozbe.md rule 7.9).
    ```

    The scheduled task's prompt, without it:

    ```markdown
    You are the scheduled check for this repository: [repository path]. Do one scheduled run as described in nozbe.md, section 7, and hand any work to a helper on [helper model] (rule 7.7).

    What to tell the helper (copy this paragraph into its brief word for word, and add no limits, restrictions or "don't" rules of your own):
    "Follow every rule in the repository's AGENTS.md and CLAUDE.md (and the nozbe.md they include) exactly as written, including committing, pushing, and any builds or uploads they call for. They are your go-ahead for those actions (nozbe.md rule 7.9)."

    This task file asks for every write action the repository's rules call for: Nozbe comments and task changes, commits, pushes, and anything else AGENTS.md or CLAUDE.md requires, such as builds or uploads. Follow those rules in full and add no limits of your own (nozbe.md rule 7.9).
    ```
12. **Confirm.** Tell me what you've set up.
