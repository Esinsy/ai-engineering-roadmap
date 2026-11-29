# 0.2 Files and folders in the Explorer

## In my own words (3 bullets)

- The Explorer is the file cabinet of the workspace: New File / New Folder create inside the selected folder, Enter renames, Delete moves to the Trash (undo with `Cmd+Z`), and I can drag to move. Right-click gives Copy Path, Copy Relative Path, Reveal in Finder, Open in Integrated Terminal and Open to the Side.
- The letters and colours compare each file with the last commit (Git's "last photo"): **U** green = untracked (new, Git has never saved it), **M** yellow = modified, **D** red = deleted (only visible in Source Control, because the file is gone from disk), grey = ignored by `.gitignore` (e.g. `.env`, `*.tr.md`, `screens/`). A dot on a folder means something inside it changed.
- **Outline** is the table of contents of the active file: Markdown headings, or `def`/`class` in a `.py` file. Click a heading to jump there; it follows the cursor. **Timeline** is the file's photo album: Git commits plus local "File Saved" snapshots; clicking one opens a diff (red = old, green = new).

## Shortcuts I want to remember

In the Explorer (focus it first with `Cmd+Shift+E`):

- `↑` `↓` move · `→` / `←` open / close a folder · `Cmd+←` collapse all
- `Enter`: **rename** (on a Mac it does not open the file) · `Esc` cancels
- `Space`: open in the same group and stay in the Explorer · `Cmd+↓`: open and jump into the file · `Ctrl+Enter`: open to the side
- `Cmd+⌫`: delete (to the Trash) · `Cmd+Z`: undo
- `Cmd+C` / `Cmd+X` → select a folder → `Cmd+V`: copy / move (same name → ` copy` is added)
- `Option+Cmd+C`: copy absolute path · `Option+Shift+Cmd+C`: copy relative path · `Option+Cmd+R`: reveal in Finder
- New File / New Folder have no default shortcut: right-click the folder → New File… / New Folder…

Everywhere:

- `Cmd+P` → file name → `Enter`: open any file · `Ctrl+Tab`: switch between open tabs
- `Cmd+Shift+O`: jump to a heading / function (keyboard Outline)
- `Ctrl+Shift+G`: Source Control (only the changed files) · `Cmd+J`: terminal
- Terminal: `pwd` (where am I?), `cd` + `Tab` to autocomplete, `code file.csv` to open a file
- `Cmd+Shift+P` → "File: Revert File": throw away unsaved changes
- `Cmd+W`: close the active tab (click into the right editor first, or it closes Claude Code)
- `Cmd+1` / `Cmd+2`: focus the left / right editor group (click with the mouse when the focus is in Claude Code)
- Option+click a file, or right-click → Open to the Side: open it in a split
- `Cmd+Shift+P` → "View: Reopen Editor With…" → Text Editor: switch a Preview back to text
- `Cmd+K` then `V`: Markdown preview to the side
- `Cmd+Esc`: reopen Claude Code; the clock icon (Past Conversations) brings back an old chat

## Where I got stuck

- `Cmd+2` jumped to the Explorer instead of the right editor: the focus was in Claude Code's chat box, which catches some shortcuts. Clicking the editor works.
- `.md` files opened as Markdown Preview (a setting in my `settings.json`), so Outline didn't work properly. I removed the setting; now `.md` opens as text.
- Outline said "No active editor" when I clicked into Claude Code to type: it only shows the file that has the focus.
- `code sales.csv` opened an empty, unsaved `sales.csv`: the terminal was in the wrong folder, so VS Code created a new file there. Check with `pwd` first; close the ghost file with `Cmd+W` → `Cmd+D` (Don't Save).
- I opened `Untitled-1` by mistake: it is only in memory, not on disk. Real files come from right-click → New File… in the right folder.
- Two VS Code apps in "Open With": an old 1.97.2 copy in the iCloud archive (moved to the Trash). Use the one in `/Applications`.
