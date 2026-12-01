# 0.9 The Python extension in depth

## In my own words (3 bullets)

- The interpreter must be `.venv` (Python: Select Interpreter; the Status Bar only shows it when a `.py` file has focus). ▷ and cells use VS Code's interpreter; `python` in the terminal uses whatever is active there.
- IntelliSense (`Ctrl+Space`, `Shift+Cmd+Space`, `Cmd+K Cmd+I`), Ruff warnings in the Problems panel (`Shift+Cmd+M`), Quick Fix (`Cmd+.`, read the option before Enter), Format Document (`Shift+Option+F`). Format on save does not run on `afterDelay` auto saves, only on a manual `Cmd+S`.
- The debugger is a pause button for code: a breakpoint (`F9`) stops before that line runs (yellow = next line), Variables shows current values, `F10` steps one line, `F11` goes into a function, `F5` runs to the next breakpoint, `Shift+F5` stops. Predict the next value, then step and check.

## Shortcuts I want to remember

- `Shift+Cmd+P` → Python: Select Interpreter
- `Ctrl+Space` suggestions · `Shift+Cmd+Space` parameter hints · `Cmd+K Cmd+I` hover docs
- `Shift+Cmd+M` Problems · `Cmd+.` Quick Fix · `Shift+Option+F` Format Document
- `F9` breakpoint · `F5` start / continue · `F10` step over · `F11` step into · `Shift+F11` step out · `Shift+F5` stop (MacBook: add `fn`)

## Error log (error → cause → fix)

- `SyntaxError` on `>>> git add -A` → typed a shell command into the Python REPL → `exit()` first, run git at the `%` prompt.
- `zsh: command not found: total`, `zsh: bad pattern: [100,` → pasted Python code at the `%` shell prompt → Python code goes into a `.py` file; run it with ▷, `F5` or `python file.py`.

## Where I got stuck

- Why debug at all: a wrong result without an error message; the debugger shows where a value goes wrong without adding `print`s (VAR replay analogy).
- Mixing the two prompts: `%` = zsh (shell commands), `>>>` = Python. Look at the prompt before typing.
