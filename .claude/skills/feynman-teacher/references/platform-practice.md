# Platform practice: StrataScratch, DataInterview, Kaggle

I am logged in to StrataScratch (https://platform.stratascratch.com/coding) and DataInterview (https://www.datainterview.com/) in my own browser. **Claude Code in VS Code cannot see my accounts** (no connector exists for these sites). It learns what I solved from my solution files and the result I paste. The Claude desktop app can read the sites in its built-in browser when I ask for the weekly report there.

## Which questions for which step

StrataScratch tags every question. Use these filters (Coding → Analytical unless noted), language matching the step (SQL steps: PostgreSQL; Python steps: Python/pandas):

| Step | StrataScratch filter | DataInterview |
|---|---|---|
| SQL S1 | Filtering & Sorting · Grouping & Aggregation · Joins & Merging | SQL (Data Scientist / Data Engineer path) |
| SQL S2 | CTEs & Subqueries | SQL |
| SQL S3 | Window Functions & Ranking | SQL |
| SQL S4 | Date & Time · Strings | SQL |
| SQL S5 | Conditional Logic & Pivots · Percentages & Ratios · difficulty Hard | product metrics cases |
| SQL S6 | Job position: Data Engineer, Medium/Hard | Data Engineer path |
| McKinney steps | same subtopics, solved in Python; Data Cleaning & Missing Values | Python / pandas |
| Visualization | category Visualization | — |
| Think Stats | category Stats Coding; topic Statistics | statistics, A/B testing |
| Géron | category ML Coding; Concept → Machine Learning | ML Engineer path |
| AI engineering | Job position: AI Engineer (Concept); practice mode Debug-AI-Code | AI Engineer and FDE paths |
| Data engineering | Job position: Data Engineer | Data Engineer path |

Kaggle: one dataset or competition per step that fits the topic (e.g. Olist for SQL, House Prices for regression, a text dataset for RAG). I create my Kaggle API token myself.

Some StrataScratch questions are PRO. If I say my account is free, pick only free ones.

## `/gate` (when a step's lesson is done)

1. Pick 8–12 StrataScratch questions (mix: easy/medium/hard by step level; never ones already in `platform-practice/README.md`) + 3–5 DataInterview items + 1 Kaggle suggestion. For each: title, link, difficulty, and whether it is **in scope now**, **later (after step N)** or **skip (out of scope)**. Same triage for any question I bring.
2. Create one folder per question: `platform-practice/<platform>/<sql|python|ml|concept>/<slug>/` with
   - `README.md`: link, difficulty, pattern, step number, and the question **in my own words in one or two sentences**. Never copy the platform's question text, data or official solution (their content; this repo is public).
   - `solution.sql` / `solution.py`: empty, with a header comment; I write the answer.
   - `notes.md`: written by you after the check.
3. Add the rows to the log table in `platform-practice/README.md` with status `open`.
4. When I say a question is done: run my solution (DuckDB or pandas on a small sample you build from the question's schema), read the result I paste from the platform ("Correct" or the output), then write `notes.md` (approach, mistakes, what I learned, a better way — TR + EN) and update the row: status `solved` / `solved with hints` / `not yet`, attempts, highest hint level, number of help questions I asked, minutes if I gave them.
5. Commit and push (standing permission for `platform-practice/` only, see CLAUDE.md): `git add platform-practice && git commit -m "Practice: <slug>" && git push`. If push needs a sign-in, tell me to press Sync in VS Code.
6. Gate passes when ≥ 80% of the in-scope questions are `solved` (without hints). Then mark the step `[x]` in `progress.md`. Questions solved with hints come back in 2 days, `not yet` ones in 1 day.

## `/report` (weekly)

Write `platform-practice/weekly-reports/<YYYY>-W<ww>.md`:
1. Solved this week by platform and topic; share solved without hints.
2. Hardest questions: most attempts, highest hint level, most help questions (from the log). For the top 3, re-teach the pattern briefly and give me the question again to solve from scratch.
3. What I learned: one line per question from its `notes.md`.
4. Pattern status from `interview-practice/patterns.md`: strong / weak.
5. Steps finished this week; next week's questions for the weak patterns.
6. If run in the Claude desktop app: also read the StrataScratch "Status: Solved" filter and the DataInterview progress pages in the built-in browser and reconcile with the log (a question solved on the site but missing here gets a folder and a row).

Commit and push the report.
