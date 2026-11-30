# 03 · SQL and data modeling

Query, join and model data with SQL; build a layered warehouse on public data with DuckDB.

Status: Not started · Prerequisites: 02 Python (Practical Python ch. 1–3)

## Sources

- [Software Carpentry — Databases and SQL](https://swcarpentry.github.io/sql-novice-survey/) — open lesson, CC BY
- [DuckDB documentation](https://duckdb.org/docs/) — advanced analytical SQL

Book PDFs go in `_books/` inside this folder. It is git-ignored: books are never published, only linked.

## Environment

DuckDB in the VS Code terminal and from Python. Every lesson starts by downloading a public dataset; no old local files.

## Lesson groups

Start a group in Claude Code with `teach 03.<group number>` (e.g. `teach 03.1`). One lesson = one chapter or module of the source.

| # | Folder | Chapters | You learn |
|---|---|---|---|
| 03.1 | [`01-basic-queries/`](01-basic-queries/) | SWC: Selecting Data → Sorting and Removing Duplicates → Filtering → Calculating New Values → Missing Data | SELECT, WHERE, ORDER BY, NULL logic |
| 03.2 | [`02-joins-and-aggregation/`](02-joins-and-aggregation/) | SWC: Aggregation → Combining Data → Data Hygiene → Creating and Modifying Data | GROUP BY, join types, normalization |
| 03.3 | [`03-python-and-sql/`](03-python-and-sql/) | SWC: Programming with Databases – Python | Querying from Python, into pandas |
| 03.4 | [`04-advanced-analytical-sql/`](04-advanced-analytical-sql/) | DuckDB docs (lessons written by Claude) | CTEs, window functions (ROW_NUMBER, LAG, moving averages), reading Parquet |
| 03.5 | [`05-warehouse-project/`](05-warehouse-project/) | Olist Brazilian e-commerce dataset (Kaggle, public) | Bronze/silver/gold layers, star schema, data quality tests |

## Also in this folder

- [`readings.md`](readings.md): papers, blogs, newsletters by subtopic
- [`practice.md`](practice.md): exercises and interview prep
- [`projects.md`](projects.md): projects with prerequisites, plus Kaggle ideas
