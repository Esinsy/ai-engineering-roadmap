# 0.3 The editor, tabs and editor groups

## In my own words (3 bullets)

- A preview tab (italic name, opened with `Space` or a single click) is temporary: the next file I look at replaces it, so browsing 10 files leaves 1 tab. Editing the file, double-clicking the tab or `Cmd+K Enter` (Keep Editor) makes it a normal tab.
- The dot on a tab means unsaved changes; Auto Save (`afterDelay`) saves about a second after I stop typing. The dot next to a folder in the Explorer is different: Git says something inside changed. Closing a tab never deletes the file.
- Splitting the editor makes editor groups (piles of paper on the desk). `Cmd+1` / `Cmd+2` switch between groups, `Ctrl+1…9` switch between tabs inside a group. Close Others / Close All only act on the active group.

## Shortcuts I want to remember

- `Cmd+K Enter`: keep a preview tab · `Cmd+S` / `Option+Cmd+S`: save / save all
- `Ctrl+Tab`: back to the last tab · `Option+Cmd+←/→`: neighbour tab · `Ctrl+1…9`: tab by number
- `Cmd+W` close · `Option+Cmd+T` close others · `Cmd+K W` close all · `Shift+Cmd+T` reopen
- `Cmd+Shift+P` → "View: Split Editor" · `Cmd+1` / `Cmd+2`: group · `Ctrl+Cmd+←/→`: move tab to the other group
- `Shift+Cmd+.`: breadcrumbs · `Option+Z`: word wrap · `Ctrl+G`: go to line (`line 37` in a traceback → `Ctrl+G 37`)
- `Cmd+Shift+V`: Markdown preview in place · `Cmd+K V`: preview to the side

## Where I got stuck

- Mixed up `Cmd+2` (go to editor group 2) and `Ctrl+2` (go to tab 2). Memory trick: the bigger key (Cmd) changes the bigger thing (the group).
- Thought `Ctrl+Tab` makes a preview tab permanent; it only switches tabs. Keep Editor is `Cmd+K Enter`.
- Two different dots: on a tab = unsaved; on a folder in the Explorer = Git changes inside.
