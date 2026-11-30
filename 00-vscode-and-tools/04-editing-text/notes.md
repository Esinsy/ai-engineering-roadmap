# 0.4 Editing text fast

## In my own words (3 bullets)

- Moving: `Option` = small step (a word), `Cmd` = big step (line start/end, file start/end). Adding `Shift` to any move selects while moving; `Cmd+L` selects whole lines and `Ctrl+Shift+Cmd+→` grows the selection smartly.
- With nothing selected, `Cmd+C` / `Cmd+X` take the whole line. `Option+↑/↓` moves a line, `Shift+Option+↑/↓` duplicates it, `Shift+Cmd+K` deletes it. Line numbers shift after every insert or delete, so check the number again before `Ctrl+G`.
- Multi-cursor writes in many places at once: `Cmd+D` (next match), `Shift+Cmd+L` (all matches), `Option+Cmd+↓` (cursor on the next line). `Cmd+F` / `Option+Cmd+F` find and replace in one file, `Shift+Cmd+F` searches the whole project, `Shift+Option+F` formats the code (Ruff).

## Shortcuts I want to remember

- `Option+←/→` word · `Cmd+←/→` line start/end · `Cmd+↑/↓` file start/end · add `Shift` to select
- `Cmd+L` select line · `Ctrl+Shift+Cmd+→` expand selection
- `Cmd+C` / `Cmd+X` with nothing selected: whole line · `Shift+Cmd+Z` redo
- `Option+↑/↓` move line · `Shift+Option+↑/↓` duplicate line · `Shift+Cmd+K` delete line
- `Tab` / `Shift+Tab` indent / outdent · `Cmd+Shift+7` toggle comment (German keyboard; menu: Edit → Toggle Line Comment)
- `Cmd+D` next match · `Shift+Cmd+L` all matches · `Option+Cmd+↓/↑` add a cursor below/above · `Esc` back to one cursor
- `Cmd+F` find · `Option+Cmd+F` replace · `Option+Cmd+Enter` replace all · `Option+Cmd+W` whole word · `Option+Cmd+C` match case
- `Shift+Cmd+F` search all files (`…` → files to include / exclude) · `Shift+Cmd+H` replace in all files (careful)
- `Ctrl+Space` suggestions · `Shift+Option+F` Format Document

## Where I got stuck

- Practising moved and duplicated lines by accident (extra `]` lines, the comment line moved down); fixed them with `Shift+Cmd+K`, `Cmd+X` → `Cmd+↑` → `Cmd+V`.
- `Cmd+Enter` did not add a line in a `.py` file (probably taken by the Python/Jupyter extension); `Cmd+→` then `Enter` works.
- Quiz: forgot `Shift+Cmd+L` (all matches) and `Shift+Option+↓` (duplicate line). Selecting a line and pasting replaces it instead of duplicating it.
- Opened a file through the Explorer instead of `Cmd+P` → name → Enter, which is faster.
