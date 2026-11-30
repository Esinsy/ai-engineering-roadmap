# 0.8 Four ways to run Python

## In my own words (3 bullets)

- **REPL** (Read → Eval → Print → Loop): a conversation with Python. `>>>` = "your turn", `...` = "the block continues, an empty Enter ends it". It prints the last value by itself; everything is gone after `exit()`. When copying a book example, type only what comes after `>>>` / `...`, never the prompts or the output lines.
- **Script** (`python file.py` or the ▷ button): Python reads the whole saved file top to bottom. Nothing is shown unless you `print()` it; a bare `total` line is computed and thrown away (Ruff B018 warns about it). ▷ runs the saved file on disk, so save first.
- **Cells** (`# %%`, `Shift+Enter`, Interactive Window): a script in pieces with REPL-like output; the last bare expression in a cell is shown. The kernel keeps variables in memory until Restart; running cells out of order hides bugs, so Restart → Run All before calling a file done.

## Shortcuts I want to remember

- `python` / `exit()` · empty `Enter` ends a block in the REPL
- ▷ Run Python File · `Shift+Enter` in a `# %%` file = run cell and move on · `Ctrl+Enter` = run cell, stay
- Interactive Window toolbar: Variables, Restart

## Error log (error → cause → fix)

- `SyntaxError: invalid syntax` at `>>> >>> for` → pasted the book's `>>>` / `...` prompts and output lines → type only the code after the prompt.
- `SyntaxError` at `total` (line 3 of a block) → typed the next line while the REPL still showed `...` → press Enter on an empty line first, wait for `>>>`.
- `NameError` in a loop → loop variable `i`, but `print(p ...)` used `p` → use the same name in both places.
- `SyntaxError: Perhaps you forgot a comma?` → `print("Total:" total)` → `print("Total:", total)`; also save before ▷.
- "Python is unable to parse the code … Smart Send" → pressed `Shift+Enter` in a plain script with a syntax error → fix the code; use ▷ for whole scripts.
- `NameError: name 'prices' is not defined` → ran a cell after Restart without the cells above → Run Above / Run All.

## Where I got stuck

- Understanding what to type into the REPL from a book example (fixed with the chat-screenshot analogy: type only your own messages).
- Ruff B018 "useless expression" on a bare name: right in a script, a false alarm in a `# %%` cell; switched off for the repo in `ruff.toml`.
