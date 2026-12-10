# AgentRules

This repository holds the rules for how AI works with Nozbe, in English and Polish.

## Files

- `nozbe.md`: the rules in English. **This is the source of truth.**
- `nozbe.pl.md`: the Polish translation, generated from `nozbe.md`.
- `setup.md`: a prompt that connects a repository to Nozbe and writes the team, director, agent and project to its AGENTS.md. **The English version is the source of truth.**
- `setup.pl.md`: the Polish translation, generated from `setup.md`.
- `nozbe_quick_check.py`: the scheduled quick check (`nozbe.md` rule 7.8), stdlib-only Python 3.9+. English only. Its AGENTS.md patterns must match the template in `setup.md` step 6 (and `setup.pl.md`); bump `SCRIPT_VERSION` on every change.
- `README.md`: a short description of the repository for GitHub.
- `README.pl.md`: the Polish translation of `README.md`.
- `LICENSE`: the repository's license.
- `agent.png`: a 512×512 avatar for an AI agent's Nozbe profile, in Nozbe's colors.
- `.gitignore`: keeps macOS `.DS_Store` files out of the repository.
- `AGENTS.md`: this file, with working agreements for this repository. `CLAUDE.md` only imports it, so Claude Code loads it too.
- Everything stays in the repository root, with no folders.

## Working agreements

- **English first.** Make every change in the English file (`nozbe.md`, `setup.md`, `README.md`) first. Then update its Polish file (`nozbe.pl.md`, `setup.pl.md`, `README.pl.md`) to match. Never change only the Polish file.
- **Translate using the glossary.** When updating a Polish file (`nozbe.pl.md`, `setup.pl.md`), use the glossary at the end of `nozbe.md` for Nozbe terms. Section and project names stay as they are unless the glossary gives a translation (for example "To be reviewed" → „Do sprawdzenia”).
- **Polish links.** In Polish files, links to nozbe.com point to the Polish site: add `/pl/` after `nozbe.com` (for example `https://nozbe.com/pl/` or `https://nozbe.com/pl/ai`).
- **Keep both files in step.** Each English file and its Polish file (`nozbe.md` and `nozbe.pl.md`, `setup.md` and `setup.pl.md`, `README.md` and `README.pl.md`) always have the same sections, rules and numbering.
- **General rules only.** `nozbe.md` holds rules that apply everywhere. Team, project and user names and IDs belong in each repository's own AGENTS.md, not in the rules.
- **Commit and push.** Once we've agreed on a change, commit it and push it to `main` on GitHub straight away.
- **Mark your own additions.** When a change includes something I didn't ask for, say so, so I can remove it.

## Keeping files current

- **New agreement about how we work in this repository:** propose adding it to this file (`AGENTS.md`). Quote the exact wording and add it once I agree.
- **New agreement about how to work in Nozbe:** propose adding it to `nozbe.md`, and to `nozbe.pl.md` with it. Quote the exact wording and add it once I agree.
- Do the same when an existing agreement or rule changes or no longer applies.
