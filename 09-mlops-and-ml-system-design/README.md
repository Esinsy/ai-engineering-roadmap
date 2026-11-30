# 09 · ML system design and MLOps

Turn a model into a reliable system: data, training, testing, serving, monitoring, and design interviews.

Status: Not started · Prerequisites: 05 ML, 07 Docker, 08 Data engineering

## Sources

- [Machine Learning Systems (Vijay Janapa Reddi, Harvard)](https://mlsysbook.ai) — free, PDF available
- [Made With ML (Goku Mohandas)](https://github.com/GokuMohandas/Made-With-ML) — free, MIT
- [Chip Huyen — Designing Machine Learning Systems](https://github.com/chiphuyen/dmls-book) — paid book; free chapter summaries in the repo

Book PDFs go in `_books/` inside this folder. It is git-ignored: books are never published, only linked.

## Environment

MLflow, FastAPI, pytest and GitHub Actions; needs 05, 07 and 08.

## Lesson groups

Start a group in Claude Code with `teach 09.<group number>` (e.g. `teach 09.1`). One lesson = one chapter or module of the source.

| # | Folder | Chapters | You learn |
|---|---|---|---|
| 09.1 | [`01-systems-thinking/`](01-systems-thinking/) | MLSysBook foundations + Made With ML: Product, Systems | From business problem to ML system, requirements |
| 09.2 | [`02-data-and-features/`](02-data-and-features/) | MLSysBook data engineering + Made With ML: Data | Labeling, distribution shift, feature stores |
| 09.3 | [`03-training-and-tracking/`](03-training-and-tracking/) | MLSysBook training + Made With ML: Training, Tuning, Evaluation | Reproducible training, MLflow |
| 09.4 | [`04-software-and-testing/`](04-software-and-testing/) | Made With ML: Scripting → Testing (code, data, models) | Notebook to package, pytest, data validation |
| 09.5 | [`05-serving/`](05-serving/) | MLSysBook optimization and serving + Made With ML: Serving | Batch vs real-time, FastAPI, latency and cost |
| 09.6 | [`06-production/`](06-production/) | MLSysBook ML operations + Made With ML: CI/CD, Monitoring | GitHub Actions, drift monitoring, retraining |
| 09.7 | [`07-design-practice/`](07-design-practice/) | Machine Learning Interviews + DMLS summaries | “Design a recommender / forecasting system”, mock interviews with Claude |

## Also in this folder

- [`readings.md`](readings.md): papers, blogs, newsletters by subtopic
- [`practice.md`](practice.md): exercises and interview prep
- [`projects.md`](projects.md): projects with prerequisites, plus Kaggle ideas
