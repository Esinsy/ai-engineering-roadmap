# 08 · Data engineering

Build an end-to-end, tested, scheduled pipeline: ingestion, warehouse, dbt, Airflow, quality, streaming and Spark.

Status: Not started · Prerequisites: 03 SQL, 07 Docker

## Sources

- [Practical Data Engineering (Leanpub, 2026)](https://leanpub.com/data-engineering-en) — paid e-book; runs on a laptop
- [Learning Spark, 2nd edition](https://pages.databricks.com/202003-US-EB-Learning-Spark-2nd-Edition_01_Downloadpage.html) — free from Databricks
- [DataExpert-io/data-engineer-handbook](https://github.com/DataExpert-io/data-engineer-handbook) — roadmap and resources

Book PDFs go in `_books/` inside this folder. It is git-ignored: books are never published, only linked.

## Environment

DuckDB, dbt and Airflow locally with Docker Compose (needs 03 and 07).

## Lesson groups

Start a group in Claude Code with `teach 08.<group number>` (e.g. `teach 08.1`). One lesson = one chapter or module of the source.

| # | Folder | Chapters | You learn |
|---|---|---|---|
| 08.1 | [`01-ingestion-and-loading/`](01-ingestion-and-loading/) | Practical DE: ingestion → loading | APIs and files into DuckDB |
| 08.2 | [`02-modeling-and-dbt/`](02-modeling-and-dbt/) | Practical DE: data modeling → dbt | Layered models, tested SQL transformations |
| 08.3 | [`03-orchestration/`](03-orchestration/) | Practical DE: Airflow | DAGs, scheduling, retries, dependencies |
| 08.4 | [`04-reliability/`](04-reliability/) | Practical DE: data quality → observability → performance | Data tests, monitoring, speed |
| 08.5 | [`05-streaming/`](05-streaming/) | Practical DE: streaming + Learning Spark 8 Structured Streaming | Real-time data |
| 08.6 | [`06-big-data-with-spark/`](06-big-data-with-spark/) | Learning Spark 1–5, 7, 9: basics → Spark SQL → data sources → performance → Delta Lake | PySpark, Parquet, lakehouse tables |
| 08.7 | [`07-pipeline-project/`](07-pipeline-project/) | 03 warehouse + dbt + Airflow + Docker Compose | End-to-end scheduled, tested pipeline |

## Also in this folder

- [`readings.md`](readings.md): papers, blogs, newsletters by subtopic
- [`practice.md`](practice.md): exercises and interview prep
- [`projects.md`](projects.md): projects with prerequisites, plus Kaggle ideas
