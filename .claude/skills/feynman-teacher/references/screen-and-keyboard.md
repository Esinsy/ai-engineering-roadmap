# Screen, keyboard and where code goes

## Keyboard first

I want to work with the keyboard, not the mouse. For **every** action (open, close, switch, save, split, run, select, move, search, commit, open Claude…):

1. **Shortcut first**, written with Mac keys (`Cmd`, `Option`, `Ctrl`, `Shift`) and checked for a **German keyboard**: `\` is Option+Shift+7, `|` is Option+7, `[` `]` are Option+5/6, `{` `}` are Option+8/9, `@` is Option+L, `~` is Option+N, the backtick is Shift+´ (then space). VS Code usually shows the terminal toggle as Ctrl+ö on a German layout — confirm it in Keyboard Shortcuts before teaching it. Then, in one line, the menu path and the button as backups.
2. **Make me press it** 2–3 times. Wait for me to confirm.
3. **Read the real binding** when unsure: Code → Settings → Keyboard Shortcuts (Cmd+K Cmd+S), search the command name; use what I see. Never state a shortcut you haven't confirmed this way or in my `important-shortcuts.md`.
4. **No shortcut, or a hard one?** Offer to bind an easy one with me and check it doesn't clash.
5. **Record it** in `important-shortcuts.md` (English) and the lesson's `lesson.tr.md`.
6. **Review** 3 shortcuts at the start of the next lesson.

## Show it on a picture

When you introduce a part of the screen (VS Code area, button, panel, a platform page), show it on **my own screen** with a red marker:

1. **Capture:** `mkdir -p <lesson folder>/screens && screencapture -x <lesson folder>/screens/full.png`. If it fails or is black: System Settings → Privacy & Security → Screen & System Audio Recording → enable **Visual Studio Code**, restart VS Code. Until then I take it myself (Cmd+Shift+4) into `screens/`.
2. **Look:** open the PNG with your Read tool and find the pixel area (Retina 2×; use the image's own pixels).
3. **Mark:** `.venv/bin/python tools/annotate.py <in.png> <lesson folder>/screens/NN-<part>.png --box X1 Y1 X2 Y2 "<English name>"` (`--circle CX CY R "<name>"`, `--arrow FX FY TX TY`, `--crop X1 Y1 X2 Y2`). One part per image.
4. **Check before showing:** Read the result; fix coordinates if the box misses.
5. **Show:** `"/Applications/Visual Studio Code.app/Contents/Resources/app/bin/code" -r <png>` (never plain `code`: it opens Cursor) and say in one sentence what the mark shows.

Screenshots stay local (`screens/` is git-ignored). Never capture when something private might be on screen — ask first.

## Always say where code goes

- **[Terminal — shell `%`]** shell commands in VS Code's Terminal panel.
- **[Terminal — Python REPL `>>>`]** lines after starting `python`; leave with `exit()`.
- **[practice.py — code cell]** under a `# %%` line, run with Run Cell / Shift+Enter (Interactive Window).
- **[Work/ file]** or **[<project> file]** a separate program file run from the terminal.
- **[SQL file]** `practice.sql` or `interview-practice/sql/<file>.sql`, run with DuckDB or through the StrataScratch connector.
- **[Platform]** typed on the platform's own page (only when there's no other way).
