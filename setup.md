# Setting Up a Repository for Working with Nozbe

> **Source of truth.** This English file is the master version.
> `setup.pl.md` is translated from it — make every change here first, then regenerate the Polish file.

Use this prompt in a repository once Nozbe is connected over MCP. It checks Nozbe, asks me for what's missing and writes the result to the repository's AGENTS.md, so that `nozbe.md` knows which team, people and project to use. AGENTS.md works with any AI agent; CLAUDE.md only imports it, so Claude Code reads it too.

## Steps

1. **Check the connection.** Confirm that you can reach Nozbe and see which account is signed in. If you can't, stop and tell me to connect Nozbe over MCP first.
2. **Agent.** The MCP connection must use the agent's account, not the director's. Show me the signed-in account and ask whether it's the agent. If it isn't, tell me to log out of the Nozbe desktop app, log in as the agent and refresh the MCP connection, then check again. Once I confirm the agent is signed in, take the agent's user ID from that account. Its team member ID comes in step 3.
3. **Team.** List the teams (workspaces) the agent belongs to and ask which one this repository works in. If there's only one, ask me to confirm it. Once the team is chosen, take the agent's team member ID in that team from the signed-in account.
4. **Director.** List the other members of that team and ask which one is me, the director.

   For both people, note their Nozbe username (the one written after "@" in a mention), their user ID (their account, the same in every team) and their team member ID in this team (Nozbe uses it for assignees and comment authors). If a username isn't shown, ask me for it.
5. **Project.** Find the repository's name (the name of its folder). Look in the team for a project with the same name.
   - If there is one, ask me to confirm it's the project for this repository.
   - If there isn't, propose creating it. Once I agree, create a project with the repository's name in the team, visible to the entire team.
6. **Write AGENTS.md.** Show me what you'll add, then add it to the repository's AGENTS.md once I agree (create the file if it doesn't exist):

   ```markdown
   ## Nozbe

   - Team: [team name] (ID: [team_id])
   - Director: @[username] (user ID: [user_id], team member ID: [team_member_id])
   - Agent: @[username] (user ID: [user_id], team member ID: [team_member_id])
   - Project: [project name] (https://nozbe.app/teams/[team_id]/projects/[project_id])
   ```

   Then make sure Claude Code reads AGENTS.md: if there's no CLAUDE.md, create one containing only `@AGENTS.md`. If CLAUDE.md exists but doesn't import AGENTS.md, add `@AGENTS.md` at its top.
7. **Rules.** Once the Nozbe setup is done, ask me how to add the rules, `nozbe.md` from https://github.com/Nozbe/AgentRules:
   - **Copy them.** Fetch `nozbe.md` from the repository and paste its contents into AGENTS.md.
   - **Reference them.** Add `@nozbe.md` to AGENTS.md. I'll copy `nozbe.md` into the repository myself.
8. **Scheduled check.** Ask me whether tasks delegated to the agent should run on their own (nozbe.md rule 5.5). If I say yes:
   - Create a scheduled task in Claude (or the AI app I use) on this computer named "[project name]: work on tasks delegated to the agent", running every 15 minutes from 7:00 to 22:00 (cron `*/15 7-21 * * *`, in local time), with the prompt below. Fill in the repository's full path. If I give other hours, use those.
   - Add this line to the Nozbe section of AGENTS.md:

     ```markdown
     - **Scheduled check:** every 15 minutes from 7:00 to 22:00 on the director's computer (nozbe.md section 7).
     ```
   - Add `.scheduled/` to the repository's `.gitignore` (create the file if needed). The lock file goes there (nozbe.md rule 7.2).
   - Unattended runs can't ask for approval, so they're refused any shell command that isn't allowed in advance. You can't change your own permissions, so give me a terminal command to run myself that creates the repository's `.claude/settings.json` (or my AI app's equivalent) with allow rules for the commands the runs need. Fill in the repository's full path, and add the project's build and test commands if it has any. Leave out `git push` if this repository is never pushed without my consent. If `.claude/settings.json` already exists, show me the lines to add to its `allow` list instead. Once I've run it, commit the file like any other change.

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
           "Bash(date:*)"
         ]
       }
     }
     EOF
     ```
   - Tell me that the check only runs while this computer is on and the app is open.

   The scheduled task's prompt:

   ```markdown
   You are the agent for this repository: [repository path]. Do one scheduled run as described in nozbe.md, section 7.
   ```
9. **Project sections (optional).** Ask me whether to add two sections to the project: "To be reviewed" and "Documentation". If I say yes, create the ones that don't exist yet.
10. **Agent task (optional).** Ask me whether to create a task named "Agent" in the "Documentation" section, where the team writes rules for the agent as comments (nozbe.md section 6). If I say yes:
    - Create the task in the "Documentation" section (create the section if it doesn't exist yet). Delegate it to the agent (nozbe.md rule 6.3). Once it's created, note its task ID: AGENTS.md refers to the task by its ID, so the link keeps working even if the task is renamed.
    - Add this line to the Nozbe section of AGENTS.md:

      ```markdown
      - **Agent task:** [Agent](https://nozbe.app/teams/[team_id]/task_id/[task_id]) (nozbe.md section 6).
      ```
11. **Cheaper checks (optional).** Only if step 8 set up a scheduled check. Most checks find nothing to do, so ask me whether to run them on a cheap model and hand the work to a helper on a stronger one (nozbe.md rule 7.7). If I say yes:
    - Ask which models to use. Suggest the cheapest for the check (for example Claude Haiku) and the strongest for the helper (for example Claude Opus).
    - Set the scheduled task's model to the check's model and replace its prompt with the one below.
    - Change the scheduled check line in AGENTS.md to:

      ```markdown
      - **Scheduled check:** every 15 minutes from 7:00 to 22:00 on the director's computer, on [check model], with work handed to a helper on [helper model] (nozbe.md section 7, rule 7.7).
      ```
    - Offer a test: delegate a task to the agent ("reply in a comment with the output of `date`"). After the next run, check that it has a plan, the reply, a pinned checklist, sits in "To be reviewed" assigned to me, and that `.scheduled/` is empty.

    The scheduled task's prompt:

    ```markdown
    You are the scheduled check for this repository: [repository path]. Do one scheduled run as described in nozbe.md, section 7, and hand any work to a helper on [helper model] (rule 7.7).
    ```
12. **Confirm.** Tell me what you've set up.
