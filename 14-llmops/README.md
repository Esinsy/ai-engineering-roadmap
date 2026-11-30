# 14 · LLMOps: evaluation, monitoring, cost

Keep LLM applications reliable, measurable and affordable in production.

Status: Not started · Prerequisites: 13 LLM applications, 09 MLOps

## Sources

- [Chip Huyen — AI Engineering (O'Reilly, 2025)](https://github.com/chiphuyen/aie-book) — paid book; free chapter summaries and notes in the repo
- Iusztin & Labonne — LLM Engineer's Handbook (optional) — paid; end-to-end build to AWS

Book PDFs go in `_books/` inside this folder. It is git-ignored: books are never published, only linked.

## Environment

Your 13 application, plus tracing (e.g. MLflow or Langfuse) and GitHub Actions.

## Lesson groups

Start a group in Claude Code with `teach 14.<group number>` (e.g. `teach 14.1`). One lesson = one chapter or module of the source.

| # | Folder | Chapters | You learn |
|---|---|---|---|
| 14.1 | [`01-foundation-models/`](01-foundation-models/) | AI Engineering 1 Introduction → 2 Understanding Foundation Models | Model choice, sampling, cost vs quality |
| 14.2 | [`02-evaluation/`](02-evaluation/) | AI Engineering 3 Evaluation Methodology → 4 Evaluate AI Systems | Eval sets, LLM-as-judge, regression tests |
| 14.3 | [`03-prompts-and-context/`](03-prompts-and-context/) | AI Engineering 5 Prompt Engineering → 6 RAG and Agents | Prompt versioning in Git, injection defense |
| 14.4 | [`04-finetuning-and-data/`](04-finetuning-and-data/) | AI Engineering 7 Finetuning → 8 Dataset Engineering | When to fine-tune, data quality |
| 14.5 | [`05-inference/`](05-inference/) | AI Engineering 9 Inference Optimization | Caching, batching, model size, latency and token cost |
| 14.6 | [`06-production-architecture/`](06-production-architecture/) | AI Engineering 10 Architecture and User Feedback | Observability, guardrails, feedback; deploy on Bedrock |

## Also in this folder

- [`readings.md`](readings.md): papers, blogs, newsletters by subtopic
- [`practice.md`](practice.md): exercises and interview prep
- [`projects.md`](projects.md): projects with prerequisites, plus Kaggle ideas
