# Teacher errata

Every real teaching mistake, so it never repeats. Claude reads this at the start of each session.

| Date | Lesson | What was wrong | Correct version | Cause |
|---|---|---|---|---|
| 2026-12-01 | 0.8 step 3 | Gave a script with a bare `total` line without warning that Ruff (B018 "useless expression") would flag it; the learner hit an unexplained warning. | Say in advance when an example will trigger a linter warning and why; in `# %%` cells B018 is a false alarm (now ignored in `ruff.toml`). | Did not run Ruff on the snippet before giving it. |
| 2026-12-01 | 0.8–0.9 | Moved too fast (REPL, debugger) without the "why" first; learner asked twice to restart from zero. | Start each new tool with the purpose and an analogy, then one action per message. | Skipped the simple-picture step to save time. |
