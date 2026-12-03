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

Lesson: a specific, checkable rule in the root CLAUDE.md was followed; a rule that has to be picked up mid-session from a subfolder was not. A rule that must never break needs a permission rule or a hook (lab 02, lab 05).

## Where I got stuck

- The two-session test was confusing (which window to type in). Fixed by labelling every line with its window.
