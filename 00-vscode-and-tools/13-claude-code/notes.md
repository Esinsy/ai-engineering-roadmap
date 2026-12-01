# 0.13 Claude Code inside VS Code

## In my own words (3 bullets)

- Open: `Shift+Cmd+Esc` works from anywhere (new tab); `Cmd+Esc` only with the cursor in a file. Send a selection with `Option+K` (adds an `@file#lines` mention) or type `@file`.
- `Esc` stops Claude while it works; `/clear` starts a fresh conversation; `/` lists commands (`/context`, `/model`, `/help`). Before editing files or running commands Claude asks for permission and shows a diff: read it, say No if unclear.
- One conversation per lesson: a long conversation fills the context window and old topics leak into the new one; `progress.md` keeps where I stopped. Our repo steers Claude with `CLAUDE.md`, the `feynman-teacher` skill and the commands `teach`, `next`, `hint`, `check`, `done`.

## Where I got stuck

- Did not know `Option+K`, `Esc` / `/clear` or the permission prompts yet; learned them here.
