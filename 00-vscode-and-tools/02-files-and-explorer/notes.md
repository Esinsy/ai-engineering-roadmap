# 0.2 Files and folders in the Explorer

## In my own words (3 bullets)

- The Explorer is the file cabinet of the workspace: New File / New Folder create inside the selected folder, Enter renames, Delete moves to the Trash (undo with `Cmd+Z`), and I can drag to move. Right-click gives Copy Path, Copy Relative Path, Reveal in Finder, Open in Integrated Terminal and Open to the Side.
- The letters and colours compare each file with the last commit (Git's "last photo"): **U** green = untracked (new, Git has never saved it), **M** yellow = modified, **D** red = deleted (only visible in Source Control, because the file is gone from disk), grey = ignored by `.gitignore` (e.g. `.env`, `*.tr.md`, `screens/`). A dot on a folder means something inside it changed.
- **Outline** is the table of contents of the active file: Markdown headings, or `def`/`class` in a `.py` file. Click a heading to jump there; it follows the cursor. **Timeline** is the file's photo album: Git commits plus local "File Saved" snapshots; clicking one opens a diff (red = old, green = new).

## Shortcuts I want to remember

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
