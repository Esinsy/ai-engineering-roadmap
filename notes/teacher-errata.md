# Teacher errata

Every real teaching mistake, so it never repeats. Claude reads this at the start of each session.

| Date | Lesson | What was wrong | Correct version | Cause |
|---|---|---|---|---|
| 2026-12-01 | 0.8 step 3 | Gave a script with a bare `total` line without warning that Ruff (B018 "useless expression") would flag it; the learner hit an unexplained warning. | Say in advance when an example will trigger a linter warning and why; in `# %%` cells B018 is a false alarm (now ignored in `ruff.toml`). | Did not run Ruff on the snippet before giving it. |
| 2026-12-01 | 0.8–0.9 | Moved too fast (REPL, debugger) without the "why" first; learner asked twice to restart from zero. | Start each new tool with the purpose and an analogy, then one action per message. | Skipped the simple-picture step to save time. |
| 2026-12-01 | 1.1 Ex 1.4 | Turned a "explain each line" reading exercise into fill-in-the-blank quizzes on concepts the learner had never seen; the learner got confused and asked for the content with explanation. | When a concept is new, teach it: give the full explanation (and for read-and-explain tasks, the finished comment text) line by line with the meaning, then let the learner type it and say it back. Keep quizzes for things already taught. | Applied the "don't write the solution" rule to new-concept reading tasks where it does not help. |
