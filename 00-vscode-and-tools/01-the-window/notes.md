# 0.1 The VS Code window: your desk

## In my own words (3 bullets)

- VS Code opens a whole folder (the workspace), not single files. The terminal, Python and `.venv` all start from that folder, so I always open `ai-engineering-roadmap` with File → Open Folder.
- The window is a desk: Activity Bar icons on the left open "drawers" in the Primary Side Bar, files open as tabs in the Editor, the Panel at the bottom holds the Terminal and Problems, and the Secondary Side Bar on the right can hold Claude Code.
- The Status Bar is the dashboard: Git branch (`*` = uncommitted changes), error/warning counts, encoding, line endings, language mode and the Python interpreter. It must say `.venv`, or `import pandas` fails.

## Shortcuts I want to remember

- `Cmd+P`: find a file by its **name** · `Cmd+Shift+P` (or `>` in the box): run a **command**
- `Cmd+Shift+F`: search the **contents** of all files (e.g. `read_csv`)
- `Cmd+B` Primary Side Bar · `Cmd+J` Panel · `Option+Cmd+B` Secondary Side Bar
- `Cmd+K` then `Z`: Zen mode (exit with `Esc Esc`)
- `Cmd +` / `Cmd -` zoom, `Cmd+0` reset zoom

## Where I got stuck

- Mixed up the three search boxes in the quiz: `Cmd+P` (file names), `Cmd+Shift+P` (commands) and `Cmd+Shift+F` (text inside files).
- Thought `main*` meant a remote connection. It means: branch `main` with uncommitted changes. The remote menu is the `><` icon.
- Not sure how to get a hidden Explorer back: `Cmd+B` (Side Bar closed) or click the Explorer icon / `Cmd+Shift+E` (another drawer is open).
- The error count in the Status Bar: check the source in Problems; `cSpell` is only spelling, `Pylance` is a real Python problem.
