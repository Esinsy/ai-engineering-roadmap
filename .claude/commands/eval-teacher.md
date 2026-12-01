---
description: Run the feynman-teacher test scenarios and report a score per rule
---
Run the evaluation in `.claude/skills/feynman-teacher/evals/evals.json`:

1. For each scenario, start a fresh subagent (Task tool, general-purpose) that has the feynman-teacher skill available, give it the scenario's `setup` and `user_message`, and capture its full reply. It must not see the expectations.
2. Grade each reply yourself against the scenario's `expectations` (each PASS/FAIL with a one-line reason quoting the reply). Run code if an expectation depends on whether output is correct.
3. Write the results to `.claude/skills/feynman-teacher/evals/results/<YYYY-MM-DD>.md`: a table (scenario · passed/total · failed expectations) and the overall pass rate. Compare with the previous results file if there is one.
4. For each failure, propose the smallest change to `SKILL.md` or a reference file that would fix it. Don't apply changes until I say `tamam`; after applying, re-run only the failed scenarios.
