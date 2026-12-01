# 0.10 Git inside VS Code

## In my own words (3 bullets)

- A commit is a snapshot with a message; I already commit and push from the terminal (`git add .`, `git commit -m`, `git push`, `git status`, `git log --oneline`).
- In VS Code: `Ctrl+Shift+G` opens Source Control; click a file for the diff; `+` stages, `−` unstages, ↶ discards (cannot be undone); message box + `Cmd+Enter` commits; Sync Changes pushes. Gutter marks: blue changed, green added, red deleted; click to see the old version.
- Git Graph (Status Bar) shows history and branches. `.gitignore` keeps local-only files out of GitHub: `.venv/`, `.env`, `*.tr.md`, `screens/`, `_reference-repo/`, `_books/`, PDFs.

## Shortcuts I want to remember

- `Ctrl+Shift+G` Source Control · `Cmd+Enter` commit · Git Graph in the Status Bar

## Where I got stuck

- Typing git commands at the Python `>>>` prompt (see 0.9 error log): git runs at the `%` prompt.
