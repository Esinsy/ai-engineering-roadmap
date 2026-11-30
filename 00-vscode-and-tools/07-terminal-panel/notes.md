# 0.7 The terminal inside VS Code

## In my own words (3 bullets)

- The prompt `user@Mac folder %` shows the current folder; `%` means zsh is waiting for a command. Hiding the panel (`Cmd+J`) keeps the terminal running; the trash icon or `exit` kills it.
- Several terminals: `+` for a new one, split button for side by side, the list on the right to switch, rename, kill.
- Keyboard: `Ctrl+Shift+´` to the terminal, `Cmd+1` back to the editor; `Cmd+K` clears, `Cmd+F` searches, `Cmd+↑/↓` jumps between commands, `Cmd+click` opens a path. Fix a typo with `Option+←/→` and `Ctrl+A/E` instead of holding the arrow key.

## Shortcuts I want to remember

- `Ctrl+Shift+´` terminal · `Cmd+1` editor · `Cmd+J` panel · `Cmd+K` clear
- `Option+←/→` word · `Ctrl+A` / `Ctrl+E` line start / end · `Option+Backspace` / `Ctrl+U` delete word / line
- `Ctrl+R` history search · `Ctrl+C` stop a command (copy is `Cmd+C`)

## Where I got stuck

- `ls -l` hides dot files; `ls -la` shows them.
- Venv activation order: `source .venv/bin/activate` (folder → bin → activate), and `(.venv)` appears in the prompt.
- On this Mac `code .` opens Cursor, not VS Code.
