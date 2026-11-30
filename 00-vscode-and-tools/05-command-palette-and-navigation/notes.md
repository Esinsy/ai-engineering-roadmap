# 0.5 Command Palette and moving around

## In my own words (3 bullets)

- The Command Palette (`Shift+Cmd+P`) runs any command by name, even ones without a shortcut (e.g. Sort Lines Ascending); recently used commands sit at the top. Editor commands only appear when the focus is inside a file.
- `Cmd+P` is one box with prefixes: nothing = file name, `>` = command, `:` = line, `@` = symbol in this file, `#` = symbol in the whole project.
- `F12` jumps to where something is defined (a peek list appears if it is assigned in several places), `Option+F12` peeks, `Shift+F12` lists every use, `Ctrl+-` goes back to where I was. The Problems panel (`Shift+Cmd+M`) lists errors and `F8` jumps to the next one.

## Shortcuts I want to remember

- `Shift+Cmd+P` command · `Cmd+P` file · `Cmd+P` + `>` / `:` / `@` / `#`
- `F12` definition · `Option+F12` peek · `Shift+F12` references · `Esc` close the peek
- `Ctrl+-` back · `Ctrl+Shift+-` forward (as the Go menu shows them)
- `Shift+Cmd+M` Problems panel · `F8` / `Shift+F8` next / previous problem
- `Cmd+Z` also undoes commands from the palette (e.g. Sort Lines)

## Where I got stuck

- Replace All with a search text that was too general (`"product":`) changed all 4 rows; check the match count before replacing.
- Sort Lines with nothing selected sorted the whole file; `Cmd+Z` fixed it.
- `F12` on `total_revenue` opened a peek list instead of jumping, because the variable is assigned on two lines.
- "Sort Lines" was missing from the palette: the focus was in Claude Code, not in the file. First question when something "doesn't work": where is the focus?
- Forgot `Shift+Option+↓` (duplicate line) a second time. Memory trick: Option+↓ moves, Shift = one more.
