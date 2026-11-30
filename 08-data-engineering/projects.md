# 08 Data engineering — projects

**Rule:** a project unlocks only after its prerequisite lessons are done, so it never needs a topic you have not learned. Public data only. Claude Code gives the full brief (goal, dataset, MVP, acceptance criteria, README template, commit plan) when you type `project`.

| Project | What you build | Unlocks after |
|---|---|---|
| Batch pipeline | NYC TLC monthly download → dbt → Airflow, data tests, one command with Docker Compose | group 07 |
| Spark optimization | Naive vs partitioned + broadcast-join job on a few GB of Parquet, with timings | group 06 |
| Streaming pipeline | Wikimedia EventStreams through Kafka or Redpanda, minute-level summaries | group 05 |

## Extra (Kaggle and more)

- [ ] Daily analytics pipeline on GH Archive
- [ ] Move Olist into a dbt layered model; publish dbt tests and the docs site
- [ ] Rebuild a Start Data Engineering template with your own source
- [ ] Second pipeline on a cloud warehouse (BigQuery sandbox or Snowflake trial)
