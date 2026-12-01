# 0.13 Claude Code inside VS Code

Start in Claude Code with `teach 0.13`. Claude teaches every step hands-on, one at a time, and waits for you (feynman-teacher skill). At the end it writes a Turkish cheat sheet `lesson.tr.md` here (local only).

Status: Done

## Steps

- [x] Open it: the ✳ icon, the Status Bar item, Shift+Cmd+Esc (anywhere), Cmd+Esc (only with the cursor in a file); panel vs tab
- [x] Conversations: new, history, rename, `/clear`; why a fresh conversation per lesson
- [x] Permission prompts and modes: what Claude asks before editing files or running commands; reviewing and accepting/rejecting its edits
- [x] Giving context: `@file`, Option+K (selection), Option+Cmd+K (selected files), attaching the open file
- [x] Commands: `/context`, `/model`, `/help`; Esc to stop
- [x] How this repo steers Claude: `CLAUDE.md`, the `feynman-teacher` skill; our commands `teach`, `next`, `hint`, `check`, `done`
