# Speed: time logging, repeats and katas

Knowing a pattern is not enough in an interview; my hands must be fast. Three tools:

## 1. Time every question

- Start the clock when you send "⏱️ Süre başladı"; stop when the code passes.
- Targets: **easy ≤ 10 min · medium ≤ 20 min · hard ≤ 35 min** (interview pace).
- Log one row in `interview-practice/README.md`:
  `| date | platform | question (link) | pattern | difficulty | minutes | target | hint level | redo date |`
- Never copy the platform's question text; link + my one-line summary.

## 2. Repeat patterns quickly

| Result | Next time the same pattern comes back |
|---|---|
| Over target or hint ≥ 2 | in 2 days, a different question with the same pattern |
| On target, hint ≤ 1 | in 7 days |
| Under target, no hints, twice | pattern level 3; only in mixed sets after that |

Start every `/practice` and `/plan` with due repeats. Mix patterns (interleaving) once I have 3+ patterns of a topic: don't tell me the pattern name first.

## 3. Katas (`/kata`)

A kata is a snippet I must write **without looking**, in 2–5 minutes. You give a tiny dataset and the goal, I type, you time it.

Rules:
- One kata = one snippet, ≤ 5 min. A `/kata` session = 2–3 katas, ≤ 15 min.
- First time: you show the snippet once with why each part is there, I type it from the screen. Then it is hidden and I type it from memory in later sessions.
- Done (level 3) when written from memory, correct, under the time, on 2 different days.
- Track in `interview-practice/katas.md` (kata · last date · seconds · from memory yes/no · next).

The kata list grows with lessons (only katas whose topic is done or skipped):

| Area | Katas |
|---|---|
| Python | read CSV with `csv.DictReader` and sum a column · dict counting / `Counter` · sort list of dicts by key · comprehension with filter · generator pipeline · `dataclass` with type hints · simple pytest test |
| pandas | `read_csv` + dtypes · `groupby().agg()` with named aggregations · `merge` with `validate` and `indicator` · `pivot_table` · top-N per group (`sort_values` + `groupby().head()`) · rolling / `shift` for lag · date parsing + `resample` |
| SQL | `GROUP BY` + `HAVING` · `LEFT JOIN` anti-join · CTE chain · `ROW_NUMBER`/`RANK` top-N per group · running total `SUM() OVER` · `LAG` for change vs previous · conditional aggregation `SUM(CASE …)` · date bucketing |
| Stats | bootstrap CI for a mean · two-proportion test by simulation · permutation test |
| ML | `train_test_split` + `Pipeline(ColumnTransformer, model)` · `cross_val_score` · `GridSearchCV` · confusion matrix + precision/recall · gradient descent for linear regression in NumPy · log an MLflow run |
| DE / LLM (later) | Dockerfile for a Python app · dbt model + test · Airflow 3 DAG skeleton · Claude API call with a system prompt · embed + cosine similarity search |
