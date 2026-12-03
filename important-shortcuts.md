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
| `cd ~/Desktop/DE_2026/ai-engineering-roadmap` | Go to the repo |
| `source .venv/bin/activate` | Activate the virtual environment (`deactivate` to leave) |
| `git status` | What changed since the last commit |
| `git add .` then `git commit -m "message"` | Save a snapshot |
| `git log --oneline` | List commits, one line each |
| `git diff` | Show changes not yet staged |

## 2. VS Code — general

| Shortcut | What it does |
|---|---|
| `Cmd+Shift+P` | Command Palette: run any command by name |
| `Cmd+P` | Quick Open: jump to a file by typing part of its name (skips git-ignored files such as `CLAUDE.local.md`: open those from the Explorer, `Cmd+Shift+E`) |
| `Cmd+,` | Settings |
| `Cmd+B` | Show / hide the sidebar |
| `Cmd+J` | Show / hide the bottom panel |
| ``Ctrl+` `` | Open / focus the integrated terminal |
| `Ctrl+Shift+´` | Same as ``Ctrl+` `` on a German keyboard (´ is the key right of ß): toggle the terminal |
| `Cmd+↑` / `Cmd+↓` (terminal) | Jump to the previous / next command in a long output |
| `Cmd+F` (terminal) | Search the terminal output |
| `Cmd+Click` a path (terminal) | Open that file in the editor |
| `Option+Click` (terminal) | Move the cursor to the clicked position |
| `Cmd+Shift+E` | Explorer (files) |
| `Cmd+Shift+F` | Search across all files |
| `Cmd+Shift+G` | Source Control (git) |
| `Cmd+Shift+X` | Extensions |
| `Cmd+.` | Quick Fix (read the option before pressing Enter) |
| `Shift+Option+F` | Format Document (Ruff) |
| `F9` / `F5` / `F10` / `F11` / `Shift+F5` | Debugger: breakpoint / start-continue / step over / step into / stop (add `fn` on a MacBook) |
| `Cmd+K Cmd+S` | Keyboard Shortcuts editor (read the **When** column to see where a shortcut works) |
| `Cmd+K Cmd+T` | Pick a color theme (arrows preview, Enter keeps, Esc cancels) |
| `Shift+Cmd+U` | Output panel: extension logs (pick the source from the dropdown) |
| `Cmd+Shift+P` → "Reload Window" | Restart VS Code without closing it |
| `Cmd+Shift+P` → "Open User Settings (JSON)" | Open settings.json |
| `Cmd+\` | Split the editor side by side (German keyboard: `Cmd+Shift+P` → "View: Split Editor", or the Split Editor button) |
| `Cmd+W` | Close the current tab |
| `Ctrl+Tab` | Switch between open tabs |
| `Cmd+K Z` | Zen mode (distraction-free); `Esc Esc` to leave |
| `Cmd+Shift+O` | Go to a heading / function in the current file (keyboard Outline) |
| `Cmd+P` + `>` / `:` / `@` / `#` | Quick Open prefixes: command / line / symbol in file / symbol in project |
| `Cmd+T` | Go to a symbol anywhere in the project |
| `Shift+F12` | Find all references |
| `Ctrl+-` / `Ctrl+Shift+-` | Go back / forward to where you were (Go → Back / Forward) |
| `Shift+Cmd+M` | Problems panel |
| `F8` / `Shift+F8` | Next / previous problem (use `fn` if the F keys act as media keys) |
| `Ctrl+Shift+G` | Source Control (only the changed files) |

### Explorer (focus it first with `Cmd+Shift+E`)

| Shortcut | What it does |
|---|---|
| `↑` `↓` / `→` `←` | Move / open and close a folder |
| `Cmd+←` | Collapse all folders |
| `Enter` | **Rename** (on a Mac, Enter does not open the file); `Esc` cancels |
| `Space` | Open in a preview tab (italic) and stay in the Explorer |
| `Cmd+↓` | Open the file and move the cursor into it |
| `Ctrl+Enter` | Open to the side (split) |
| `Cmd+Backspace` / `Cmd+Z` | Delete to the Trash / undo |
| `Cmd+C` or `Cmd+X` → select a folder → `Cmd+V` | Copy / move a file |
| `Option+Cmd+C` / `Option+Shift+Cmd+C` | Copy absolute / relative path |
| `Option+Cmd+R` | Reveal in Finder |
| right-click → New File… / New Folder… | No default shortcut |

### Tabs and editor groups

| Shortcut | What it does |
|---|---|
| `Cmd+K` then `Enter` | Keep Editor: turn an italic preview tab into a normal tab |
| `Option+Cmd+→` / `Option+Cmd+←` | Next / previous tab |
| `Ctrl+1` … `Ctrl+9` | Go to tab number 1…9 in the current group |
| `Cmd+1` / `Cmd+2` | Go to editor **group** 1 / 2 (left / right) |
| `Ctrl+Cmd+→` / `Ctrl+Cmd+←` | Move the tab to the right / left group |
| `Option+Cmd+T` | Close Others (in the current group; also closes Claude Code if it is there) |
| `Cmd+K` then `W` | Close All in the current group |
| `Shift+Cmd+T` | Reopen the last closed tab |
| `Cmd+S` / `Option+Cmd+S` | Save / Save All |
| `Cmd+Shift+P` → "File: Toggle Auto Save" | Auto Save on / off |
| `Cmd+Shift+P` → "File: Revert File" | Throw away unsaved changes |
| `Shift+Cmd+.` | Focus the breadcrumbs (path above the file) |
| `Option+Z` | Word wrap on / off |
| `Cmd+Shift+P` → "View: Toggle Minimap" | Minimap on / off |

## 3. VS Code — editing code

| Shortcut | What it does |
|---|---|
| `Option+←/→` · `Cmd+←/→` · `Cmd+↑/↓` | Move by word · to line start/end · to file start/end (add `Shift` to select) |
| `Cmd+L` | Select the whole line (again = add the next line) |
| `Ctrl+Shift+Cmd+→` | Expand the selection (word → quotes → brackets …) |
| `Cmd+C` / `Cmd+X` with nothing selected | Copy / cut the whole line |
| `Tab` / `Shift+Tab` | Indent / outdent |
| `Cmd+/` | Comment / uncomment the line or selection (German keyboard: `Cmd+Shift+7`, or Edit → Toggle Line Comment) |
| `Option+↑` / `Option+↓` | Move the line up / down |
| `Shift+Option+↑` / `Shift+Option+↓` | Duplicate the line up / down |
| `Cmd+Shift+K` | Delete the line |
| `Cmd+Enter` | Insert a new line below |
| `Cmd+D` | Select the next occurrence of the current word (multi-edit) |
| `Cmd+Shift+L` | Select all occurrences of the current word |
| `Option + click` | Add another cursor |
| `Option+Cmd+↓` / `Option+Cmd+↑` | Add a cursor on the line below / above (`Esc` = back to one cursor) |
| `F2` | Rename a variable everywhere |
| `F12` | Go to definition |
| `Option+F12` | Peek definition without leaving the file |
| `Cmd+.` | Quick fix (Ruff / Python suggestions, spelling fixes) |
| `Ctrl+Space` | Show auto-complete suggestions |
| `Shift+Option+F` | Format the document |
| `Cmd+F` / `Cmd+Option+F` | Find / find and replace |
| `Option+Cmd+Enter` | Replace all (in the replace box) |
| `Option+Cmd+C` / `W` / `R` | Find options: match case / whole word / regex |
| `Shift+Cmd+F` / `Shift+Cmd+H` | Search / replace across all files (`…` → files to include / exclude) |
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
| Mode indicator (bottom of the prompt box) | Switch permission mode: Manual / Accept edits / Plan / Auto |
| `claude --permission-mode plan` (terminal) | Start a terminal session in plan mode |
| `Shift+Tab` (terminal `claude` session) | Cycle permission modes |
| `/permissions` (terminal `claude` session) | List rules per tab (`←/→` switch tab, `Esc` close) |
| `Ctrl+G` (plan approval screen) | Open the plan in VS Code to edit it |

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
