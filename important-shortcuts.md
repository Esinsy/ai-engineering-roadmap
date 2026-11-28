# Important shortcuts (macOS)

Keys: **Cmd** = ⌘ · **Option** = ⌥ · **Ctrl** = ⌃ · **Shift** = ⇧

German keyboard: `\` = Option+Shift+7 · `|` = Option+7 · `[ ]` = Option+5 / 6 · `{ }` = Option+8 / 9 · `@` = Option+L · `~` = Option+N. When a shortcut needs one of these, use the menu or the button instead. To see or change any shortcut: Code → Preferences → Keyboard Shortcuts.

## 1. Terminal (zsh — Terminal app and the VS Code terminal)

### Deleting

| Shortcut | What it does |
|---|---|
| `Ctrl+U` | Delete the whole line (cursor at the end) |
| `Ctrl+C` | Cancel the current line without running it; also stops a running command |
| `Ctrl+W` | Delete one word backwards |
| `Ctrl+K` | Delete from the cursor to the end of the line |
| `Cmd+Backspace` | Delete the whole line (VS Code terminal) |

### Moving the cursor

| Shortcut | What it does |
|---|---|
| `Option + click` | Jump to the clicked position (Terminal app) |
| `Ctrl+A` / `Ctrl+E` | Start / end of the line |
| `Option+←` / `Option+→` | Jump one word left / right (Terminal app: Settings → Profiles → Keyboard → "Use Option as Meta key") |

### History and speed

| Shortcut | What it does |
|---|---|
| `↑` / `↓` | Previous / next command; fix only the wrong part and press Enter |
| `Ctrl+R` | Search command history (type part of a command, Enter to run, Ctrl+R again for older matches) |
| `Tab` | Auto-complete file and folder names; press twice to list options |
| `!!` | Repeat the last command (e.g. `sudo !!`) |
| `Ctrl+L` or `Cmd+K` | Clear the screen |
| `Ctrl+D` | Exit the shell (close the session) |
| `Cmd+T` | New terminal tab (Terminal app) |

### Daily commands in this repo

| Command | What it does |
|---|---|
| `cd ~/Desktop/DE_2026/ai-learning` | Go to the repo |
| `source .venv/bin/activate` | Activate the virtual environment (`deactivate` to leave) |
| `git status` | What changed since the last commit |
| `git add .` then `git commit -m "message"` | Save a snapshot |
| `git log --oneline` | List commits, one line each |
| `git diff` | Show changes not yet staged |

## 2. VS Code — general

| Shortcut | What it does |
|---|---|
| `Cmd+Shift+P` | Command Palette: run any command by name |
| `Cmd+P` | Quick Open: jump to a file by typing part of its name |
| `Cmd+,` | Settings |
| `Cmd+B` | Show / hide the sidebar |
| `Cmd+J` | Show / hide the bottom panel |
| ``Ctrl+` `` | Open / focus the integrated terminal |
| `Cmd+Shift+E` | Explorer (files) |
| `Cmd+Shift+F` | Search across all files |
| `Cmd+Shift+G` | Source Control (git) |
| `Cmd+Shift+X` | Extensions |
| `Cmd+\` | Split the editor side by side |
| `Cmd+W` | Close the current tab |
| `Ctrl+Tab` | Switch between open tabs |
| `Cmd+K Z` | Zen mode (distraction-free); `Esc Esc` to leave |

## 3. VS Code — editing code

| Shortcut | What it does |
|---|---|
| `Cmd+/` | Comment / uncomment the line or selection |
| `Option+↑` / `Option+↓` | Move the line up / down |
| `Shift+Option+↑` / `Shift+Option+↓` | Duplicate the line up / down |
| `Cmd+Shift+K` | Delete the line |
| `Cmd+Enter` | Insert a new line below |
| `Cmd+D` | Select the next occurrence of the current word (multi-edit) |
| `Cmd+Shift+L` | Select all occurrences of the current word |
| `Option + click` | Add another cursor |
| `F2` | Rename a variable everywhere |
| `F12` | Go to definition |
| `Option+F12` | Peek definition without leaving the file |
| `Cmd+.` | Quick fix (Ruff / Python suggestions, spelling fixes) |
| `Ctrl+Space` | Show auto-complete suggestions |
| `Shift+Option+F` | Format the document |
| `Cmd+F` / `Cmd+Option+F` | Find / find and replace |
| `Ctrl+G` | Go to line number |
| `Cmd+Z` / `Cmd+Shift+Z` | Undo / redo |

## 4. Running `# %%` cells in `.py` files (Interactive Window)

`lesson.py` and `exercise.py` are split into cells: `# %%` starts a code cell, `# %% [markdown]` a text cell. Output appears in the **Interactive Window** beside the file.

| Shortcut | What it does |
|---|---|
| `Ctrl+Enter` | Run the current cell |
| `Shift+Enter` | Run the current cell and move to the next one |
| **Run Cell** / **Run Above** / **Run Below** links above each cell | Run this cell / all cells above / this cell and all below |
| Type `# %%` on a new line | Start a new code cell |
| Type `# %% [markdown]` | Start a text cell (write each line as a `#` comment) |
| `Cmd+/` | Comment / uncomment lines |
| `python lesson.py` in the terminal | Run the whole file as a script (with `.venv` active) |

Restart the kernel and clear variables: the **Restart** button in the Interactive Window toolbar. See all variables: the **Variables** button in the same toolbar.

## 5. Claude Code (VS Code extension)

| Shortcut / command | What it does |
|---|---|
| `Cmd+Esc` | Focus the Claude Code panel — **only when the cursor is inside a file** (click into the code first) |
| `Shift+Cmd+Esc` | Open Claude Code in a new editor tab — works from anywhere |
| `Ctrl+Option+F` | Switch focus between the Claude panel and the editor |
| ✳ icon (top right of the editor, or left Activity Bar) / "✻ Claude Code" in the Status Bar | Open the panel with a click |
| `Option+K` | Insert an @-mention of the current file or selection into the prompt |
| `Option+Cmd+K` | Insert an @-mention of the files you selected |
| `@file` | Mention a file in the prompt (e.g. `@progress.md`) |
| `Esc` | Stop Claude while it's working |
| `/clear` | Start a fresh conversation (clears context) |
| `/compact` | Summarize the conversation to free up context |
| `/context` | Show how full the context window is |
| `/model` | Switch model |
| `/init` | Generate a `CLAUDE.md` for a new project |
| `/memory` | Edit `CLAUDE.md` memory files |
| `/help` | List all commands |

Prompts that fit this repo's workflow are in `study-guide.md` (section 4).

## 6. Extension shortcuts

| Shortcut | Extension | What it does |
|---|---|---|
| `Option+C` | Markdown All in One | Toggle a `- [ ]` checkbox (progress.md, READMEs) |
| `Cmd+Shift+V` | built-in | Open markdown preview |
| `Cmd+K V` | built-in | Open markdown preview side by side |
| `Cmd+B` / `Cmd+I` in a `.md` file | Markdown All in One | Bold / italic |
| `"""` + `Enter` under a `def` | autoDocstring | Insert a docstring template |
| "Git Graph" in the status bar | Git Graph | Show the commit tree |
| "Open in Data Wrangler" above a DataFrame | Data Wrangler | Explore a DataFrame as a table |

To see or change any shortcut: Code → Preferences → Keyboard Shortcuts (or `Cmd+K`, then `Cmd+S`).
