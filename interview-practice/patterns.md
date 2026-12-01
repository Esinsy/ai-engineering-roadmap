# Pattern notebook

One row per problem-solving pattern. Claude adds a pattern the first time I solve a question with it and updates the row after each repeat. The goal: recognise the pattern from the question in under a minute.

| Pattern | Area | Signal in the question | Core idea (one line) | When not to use | Example questions (links) | My level (0–3) | Best time | Next repeat |
|---|---|---|---|---|---|---|---|---|
| top-N per group | SQL / pandas | "highest/latest … for each …" | rank inside each group, keep rank ≤ N | only the max value needed → `GROUP BY` + `MAX` | | | | |
