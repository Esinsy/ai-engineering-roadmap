# 08 · Data engineering

Build an end-to-end, tested, scheduled pipeline: ingestion, warehouse, dbt, Airflow, quality, streaming and Spark.

Status: Not started · Prerequisites: 03 SQL, 07 Docker

## Sources

- [Practical Data Engineering (Leanpub, 2026)](https://leanpub.com/data-engineering-en) — paid e-book; runs on a laptop
- [Introduction to pyspark (Pedro Duarte Faria)](https://pedropark99.github.io/Introd-pyspark/) — free open book, CC BY 4.0; chapters in `_books/introduction-to-pyspark/`
- [Apache Spark documentation](https://spark.apache.org/docs/latest/) — Spark SQL guide, Structured Streaming guide, PySpark reference (free)
- [Learning Spark 2e code](https://github.com/databricks/LearningSparkV2) — the book's examples (Apache 2.0) in `_books/learning-spark-v2-code/`; the PDF itself needs a company email, so it is optional
- [Databricks Free Edition](https://www.databricks.com/learn/free-edition) — free workspace to practise Spark at scale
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
| 08.5 | [`05-streaming/`](05-streaming/) | Practical DE: streaming + Spark Structured Streaming guide | Real-time data |
| 08.6 | [`06-big-data-with-spark/`](06-big-data-with-spark/) | Introduction to pyspark → Spark SQL guide → performance tuning guide → Delta Lake docs | PySpark, Parquet, lakehouse tables |
| 08.7 | [`07-pipeline-project/`](07-pipeline-project/) | 03 warehouse + dbt + Airflow + Docker Compose | End-to-end scheduled, tested pipeline |

## Also in this folder

- [`readings.md`](readings.md): papers, blogs, newsletters by subtopic
- [`practice.md`](practice.md): exercises and interview prep
- [`projects.md`](projects.md): projects with prerequisites, plus Kaggle ideas
