# CLAUDE.md and project memory

## In my own words (3 bullets)

- CLAUDE.md is a note Claude reads at the start of every session; it steers Claude, it does not enforce anything.
- Scopes: user `~/.claude/CLAUDE.md`, project `./CLAUDE.md`, local `./CLAUDE.local.md` (git-ignored). They are concatenated, not overridden. In this repo only the project file exists (checked with `ls`).
- A CLAUDE.md in a subdirectory loads only when Claude touches a file in that folder; an edit to CLAUDE.md is seen only by a new session.

## Experiments (2026-12-03)

| Rule | Where | Test prompt | Followed? |
|---|---|---|---|
| Start the reply with `[playground-rule]` when reading/editing a file in this folder | `00-vscode-and-tools/08-running-python/playground/CLAUDE.md` (deleted after) | Read `playground/hello.py`, say what it does | No: the tag was missing. Shows that CLAUDE.md is context, not enforcement. |
| End every teaching message with a line starting with **NEXT:** | root `CLAUDE.md`, line 27 | (new session) "What is the next step in my study plan? Answer in 3 lines." | Yes: the last line started with `NEXT:` |
| Write every date as YYYY-MM-DD, also in Turkish text | `CLAUDE.local.md` (local scope, git-ignored via `.gitignore` line 77) | (new `claude` session in the terminal, 2026-12-03) "Bugünün tarihi ne? Bir hafta sonra hangi gün olur? İki kısa satırla cevap ver." (the prompt does not mention the date format) | Yes: the dates came back as YYYY-MM-DD, not "3 Aralık" |

Lesson: a specific, checkable rule in the root CLAUDE.md was followed; a rule that has to be picked up mid-session from a subfolder was not. A rule that must never break needs a permission rule or a hook (lab 02, lab 05).

## Where I got stuck

- The two-session test was confusing (which window to type in). Fixed by labelling every line with its window.
- `.gitignore`: the comment and `CLAUDE.local.md` ended up on one line, so the pattern became part of the comment. `git check-ignore -v` printed nothing until each was on its own line.

## Summary (15.1, 2026-12-03)

**What to use where**
- **CLAUDE.md:** a note read at the start of every session. It steers Claude, it does not enforce anything.
- **Four scopes:** managed, user (`~/.claude/CLAUDE.md`), project (`./CLAUDE.md`), local (`./CLAUDE.local.md` + `.gitignore`). They are concatenated, not overridden; when rules conflict, Claude may pick one arbitrarily.
- **Subdirectory CLAUDE.md:** loads on demand, when Claude touches a file in that folder. Use it for folder-specific rules.
- **`@import`:** keeps the file organized but doesn't save context (the imported file loads with its parent).
- **Auto memory:** notes Claude writes itself (`~/.claude/projects/<project>/memory/MEMORY.md`, first 200 lines / 25 KB loaded at start).

**When not to use it**
- For rules that must never break: those go to permission rules (15.2) or hooks (lab 05).
- Keep each file under 200 lines; make every rule specific and checkable.

**Gotcha:** VS Code Quick Open (`Cmd+P`) doesn't show git-ignored files. Open them from the Explorer (`Cmd+Shift+E`).

Source: https://code.claude.com/docs/en/memory (Claude Code 2.1.332)
