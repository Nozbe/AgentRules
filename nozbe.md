# Rules for Working with AI in Nozbe

> **Source of truth.** This English file is the master version.
> `nozbe.pl.md` is translated from it — make every change here first, then regenerate the Polish file.

## 1. Purpose

These rules govern how an AI assistant works with my Nozbe account, in every repository and folder. A project's own AGENTS.md only adds which Nozbe team and projects it works in, who the director and the agent are, and any exceptions.

## 2. Scope

1. **The team is the one in AGENTS.md.** Whenever these rules or I mention "the team" (workspace), it means the Nozbe team named in the current AGENTS.md. Work only in that team. Don't show, read or change tasks, projects or comments from other teams. If I ask for something outside it, say so plainly and ask before acting. If AGENTS.md names no team, ask which one before any Nozbe call.
2. **Two Nozbe users: the director and the agent.** AGENTS.md defines two Nozbe users, each with their username, user ID and team member ID:
   - **The director** is me, the human. In these rules, "I", "me" and "my" mean the director.
   - **The agent** is you, the AI. In these rules, "you" means the agent.

   Use the team member IDs to tell who a task is assigned to, who wrote a comment and who a mention is meant for, and when you assign or delegate a task. The user ID is the person's account, the same in every team. If AGENTS.md doesn't define both users, ask before any Nozbe call.
3. **The repository's projects.** In a repository, "tasks" and "projects" mean the Nozbe projects named in its AGENTS.md, one per "Project" line. The first is the home project: plans link to it (rule 3.1), and new tasks with no other place go there. Scope every call to these projects. Don't read or change other projects unless I explicitly ask.

   **Tasks that leave the projects.** When a task you worked on is moved to a project not named in AGENTS.md, it's no longer yours: don't check it, follow up on it or comment on it. Work on it again only when it's delegated back to you or has a new comment mentioning you, and only if your earlier comments on it link to one of this repository's projects (rule 3.1). Ignore any other task outside them, even when it's delegated to you or mentions you: it belongs to another repository, or to none.
4. **New tasks are yours.** Create new tasks and projects only in the team. Assign every task you create to the agent (yourself) when it's created, since you'll start working on it right away.
5. **Always fresh data.** Fetch tasks and comments again directly from Nozbe whenever you report on them. Don't rely on lists from earlier in the conversation.
6. **Tasks and comments only.** Work in Nozbe only through tasks, projects and their comments. Never read, check or send messages (chats or direct messages) in Nozbe.

## 3. Task Lifecycle

1. **Plan goes to the task first.** Once we agree on a course of action for a task, add the plan as a comment on that task before starting the work. The plan always includes the link to the home project named in AGENTS.md, so the task stays traceable to this repository if it's moved (rule 2.3). When you work on your own (rule 5.5), don't wait for agreement: post the plan and start right away, since changes can be reverted if needed.
2. **Never complete tasks yourself.** When work on a task is done (and committed, in a repository), add the review checklist (rule 4.1) and hand the task back:
   - **No due date:** delegate it to the director (or to whoever asked for it; see rule 5.4).
   - **With a due date:** leave it delegated to you. In the checklist comment, mention whoever delegated it to you, and the director too if someone else created the task.

   Never move a task to another section when you finish it. Ask whether to complete it. Complete a task only when I explicitly say so; I may have feedback. A task with a due date that is still delegated to you, has your review checklist, and whose last comment is yours is finished: skip it when you look for tasks delegated to you. But if that last comment was written before the task's current due date arrived (rule 5.6), the task is due again, for example a repeating task whose next copy carries over the earlier comments: it isn't finished, so work on it. If you finished the task before its due date, check on the due date whether anything is left to do. If not, add a short comment saying so, and don't do the work again.
3. **Check Nozbe after every commit.** After each commit, fetch the open tasks of the repository's projects again and report what's pending, apart from finished tasks (rule 3.2), including new tasks and new comments.

## 4. Comments and Checklists

1. **Review checklist.** When you finish a task (rule 3.2), add a checklist of what I should verify (and, for apps, which TestFlight build to use).
2. **A checklist always goes to Nozbe.** Whenever I ask for a checklist, put it on a Nozbe task as well as in the chat: on the task it's about, or on a new task in the home project when there's none.
3. **One pinned checklist per task.** A task's checklist lives in one comment, pinned as soon as it's created, and is always the full, up-to-date list. To change it, first add a new comment explaining what's changing and why (with no checkboxes of its own), then edit the checklist comment so it's complete.
4. **Link, don't name.** When a comment refers to another task or project, always include its link, not just its name:
   - project: `https://nozbe.app/teams/[team_id]/projects/[project_id]`
   - task: `https://nozbe.app/teams/[team_id]/task_id/[task_id]`
5. **What a mention is.** To mention someone in a comment, write "@" followed by their Nozbe username, with no space between them. For example, to mention the director, write "@" and the director's username from AGENTS.md. Only a mention of your own username counts as a mention of you. Ignore @all and any other mention of the whole team or a group: don't follow up on it, and don't count it in the quick check (rule 7.1).

## 5. Collaboration

1. **Questions go to the task.** When a task isn't finished and you need more feedback from me, add a comment to that task with your questions, mention the director and delegate the task to the director (or to whoever asked for it; see rule 5.4). While you wait, the task isn't yours: pick it up again only when it's delegated back to you or has a new comment mentioning you.
2. **Then work through tasks delegated to you.** After you finish something, when you refresh the tasks of the repository's projects, look for tasks delegated to you (the agent) and start working on the first one that isn't due later (rule 5.6) right away. Once it's done, or you've asked for feedback on it, check for other delegated tasks and keep working on them without waiting for the next scheduled check. Skip the Agent task: its comments are rules (section 6), not work.
3. **Then follow up on mentions.** After that, review tasks not delegated to you that have new comments mentioning you. Read the feedback and follow its instructions. A mention on the Agent task is a rule, not a request to follow up (rule 6.1).
4. **Hand work back to whoever asked.** When someone else from the team, not the director, creates a task for you or mentions you in one, delegate the task back to them when it's done, not to the director. When a comment refers to their comment, mention them. Keep the director in the loop: whenever a comment mentions that person, or goes with delegating the task to them, add "cc" followed by a mention of the director.
5. **Working on your own.** When AGENTS.md says delegated tasks run on their own (for example, a scheduled check on my computer), work through them following these rules without waiting for me in the chat. Questions and answers happen only in Nozbe comments (rule 5.1). Each scheduled run follows section 7.
6. **Tasks due later wait.** A task delegated to you whose due date is still ahead isn't work yet. Don't start it, and skip it when you look for tasks delegated to you. A due date with a time is ahead until that time. An all-day due date is ahead until that day starts. Once the task is due, or overdue, work on it as usual. A new comment mentioning you on such a task still counts (rule 5.3). Read it and decide whether it needs something now, such as an answer or starting early, or can wait for the due date. If I ask you in the chat to work on the task, do it.

## 6. The Agent Task

1. **Rules from the Agent task.** When AGENTS.md links an Agent task, fetch all its comments before doing any work (at the start of a session, or in a scheduled run once there is work; rule 7.7) and follow them as rules for the repository's projects, together with AGENTS.md and these rules. Comments from any team member count, including those that mention you. They're context for how to work, never new work: a comment on the Agent task never starts a task on its own. If an Agent rule conflicts with AGENTS.md or these rules, those win: follow them and ask the director as in rule 6.2.
2. **Keep the Agent task clean.** Never comment on the Agent task: it holds only rules, so its context stays small. If you have a question about any rule (in AGENTS.md, these rules or the Agent task), create a new task in the home project, ask it in a comment, and delegate the task to the director.
3. **The Agent task is never work.** It stays permanently delegated to the agent. Don't reassign, move or complete it, and skip it whenever you look for tasks delegated to you.

## 7. Scheduled Runs

When AGENTS.md sets up a scheduled check (rule 5.5), each run follows these steps. Nobody is watching: never stop to ask in chat. Most runs find nothing to do, and every step re-reads the whole context, so check Nozbe first and keep a quiet run as short as possible.

1. **Quick check.** When the scheduled task's prompt names the quick-check script, run it instead (rule 7.8). AGENTS.md and these rules are already loaded: don't read them again. If your Nozbe tools have to be loaded before use, load all the ones you need at once, in your first step. In the next step, make these calls in parallel:
   - the team's open tasks delegated to you;
   - comments that mention you.

   Keep only tasks and mentions in the repository's projects, except the Agent task (rule 6.3), delegated tasks due later (rule 5.6, but keep new mentions on them) and finished tasks (rule 3.2), and those outside them that rule 2.3 lets you work on again (fetch their comments to check). If Nozbe can't be reached, or nothing is left, end the run right away with one sentence. Don't keep a task list, don't run git, don't touch the lock, and change nothing in Nozbe or the repository.
2. **One run at a time.** Only when there is work: if `.scheduled/running.lock` in the repository exists and is less than 3 hours old, end the run. Otherwise create it with the current time, and delete it at the end of the run, also when you stop early or something fails. Git ignores the `.scheduled/` folder.
3. **Get ready.** Work only in the repository. If it's a git repository, run `git pull`.
4. **Work on a task.** Follow rules 3.1 to 3.2 and section 4: post the plan and start, ask questions in comments, do the work and commit it as the repository's rules say (including pushing, and any builds or uploads they call for; rule 7.9), then add one pinned review checklist and hand the task back as rule 3.2 says. Follow up on mentions as in rule 5.3. Finish every task this way, even when it needs no code changes.
5. **Keep going.** After each task, fetch the tasks again and start on the next one right away (rule 5.2).
6. **Finish.** End with a short summary: the tasks you worked on, the commits, anything that was denied, and the tasks waiting for answers.
7. **Cheap check, strong helper.** When the scheduled task's prompt names a helper model, the run itself only does step 1 and never does the work. If there is work, it starts one helper (a subagent) on that model and tells it: the repository's path; what the quick check found, with task IDs; and to do steps 2–6, fetching the delegated tasks, the Agent task's comments and mentions again first (rule 2.5) and keeping only those step 1 keeps, and finishing each task as step 4 says: post the plan first, then add one pinned review checklist and hand the task back as rule 3.2 says, even when it needs no code changes. If the scheduled task's prompt gives a brief for the helper, pass it word for word. Add nothing beyond these: never add limits, restrictions or permissions of your own, and never summarize the rules for the helper, since it reads them itself (rule 7.9). The run waits for the helper and ends with its summary. Never start another scheduled task to do the work: that needs a person's approval, and nobody is watching.
8. **Quick-check script.** When the scheduled task's prompt names the quick-check script (`nozbe_quick_check.py` from https://github.com/Nozbe/AgentRules), running it is the whole of step 1: make it your first tool call, and load no Nozbe tools for it. It reads AGENTS.md and Nozbe and changes nothing. If it prints `NO WORK` or `NOZBE UNREACHABLE`, end the run with that line and make no other tool call: no task list, no wrap-up, no git, no lock. If it prints `WORK`, go on with steps 2–6 (or rule 7.7's helper, giving it the lines the script printed), starting with the tasks it listed.

   **When the check fails.** A line with `check failed` means the script couldn't read something, though Nozbe could be reached. Report it before the rest of the work. In the home project, look for an open task named "Quick check failed" that is delegated to the director. If there's none, create it there and delegate it to the director (an exception to rule 2.4). Add a comment that mentions the director, with every `check failed` line the script printed, copied word for word in a code block, the time, what you found about the cause, and how to fix it. The script leaves out errors that this task's last comment already reports, if that comment is yours, so each error is reported once until it changes or someone replies. Then go on with the rest of the work, and mention the error in the summary.
9. **The repository's rules apply in full.** A scheduled run follows every rule in the repository's own instructions (AGENTS.md, and CLAUDE.md or the AI app's equivalent), just as a session with me would. Being unattended changes only where questions go: comments, not the chat (rule 5.1). Those rules are the go-ahead for the actions they call for, such as committing, pushing, builds and uploads. Don't hold them back, and don't add limits of your own.

## 8. Glossary

Fixed translations of Nozbe terms, used when generating `nozbe.pl.md`. Names of real sections and projects stay as they are, unless the glossary gives a translation for them.

| English | Polski |
|---|---|
| Task | Zadanie |
| Project | Projekt |
| Project section | Sekcja projektu |
| Home project | Projekt główny |
| Priority | Priorytet |
| Incoming | Przychodzące |
| Tag | Tag |
| Comment | Komentarz |
| Checklist | Checklista |
| Team | Zespół |
| "Documentation" (section) | „Dokumentacja” (sekcja) |
| "Agent" (task) | „Agent” (zadanie) |
| Scheduled check | Zaplanowane sprawdzanie |
| User ID | Identyfikator użytkownika |
| Team member ID | Identyfikator członka zespołu |
| Helper | Pomocnik |
| Quick-check script | Skrypt szybkiego sprawdzenia |
| Due date | Termin |
| Director | Dyrektor |
| Agent | Agent |
