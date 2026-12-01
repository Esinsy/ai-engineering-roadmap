# AI Learning — Data Science, ML Engineering & AI Engineering

![status](https://img.shields.io/badge/status-active-brightgreen) ![focus](https://img.shields.io/badge/focus-DS%20%C2%B7%20MLOps%20%C2%B7%20LLMOps-blue) ![method](https://img.shields.io/badge/method-Feynman%20%2B%20Claude%20Code-orange)

A public, structured learning journey by a data scientist and data engineer with 9 years of industry experience (industrial AI, predictive maintenance, MLOps), deepening into **production ML, data engineering and AI/LLM engineering**. Every topic is studied from a primary book or open-source course, practiced hands-on, tested with interview-style problems, and closed with a portfolio project.

## How I learn

- **One source per topic, lesson by lesson.** A book or a high-quality open course is split into lessons; each lesson has its own folder with practice code and notes.
- **Feynman method, AI-assisted.** [Claude Code](https://docs.claude.com/en/docs/claude-code/overview) acts as a tutor: simple picture → hands-on → check question → precise version → real-world use cases → debugging drill → practice. The teaching rules are versioned in this repo ([`CLAUDE.md`](CLAUDE.md), [`.claude/skills/feynman-teacher/`](.claude/skills/feynman-teacher/)).
- **I write the code.** Exercises, interview problems and projects are solved by me; the AI reviews, gives hints and never writes solutions.
- **Interview-ready practice.** Each topic ends with timed coding problems (StrataScratch), concept questions, case and system-design rehearsals, and STAR write-ups.
- **Readings.** Papers, engineering blogs and newsletters per topic, with notes in `reading-notes.md`.

## Roadmap and progress

| # | Topic | Main source | Status |
| --- | --- | --- | --- |
| 00 | VS Code and developer tools | Hands-on lessons with Claude Code | 🟢 13 / 14 lessons |
| 01 | Python | Beazley — *Practical Python*, *Python Mastery*; VanderPlas — *Python Data Science Handbook* | 🟡 Started |
| 02 | SQL and data modeling | Software Carpentry *Databases and SQL*, DuckDB | ⚪ Planned |
| 03 | Statistics and causal inference | Downey — *Think Stats 3e*; Facure — *Causal Inference for the Brave and True* | ⚪ Planned |
| 04 | Machine learning | *ISLP*; Géron — *Hands-On Machine Learning (Scikit-Learn & PyTorch)* | ⚪ Planned |
| 05 | Linux, shell and Git | *The Linux Command Line* (Shotts), *Pro Git* | ⚪ Planned |
| 06 | Time series forecasting | Hyndman et al. — *Forecasting: Principles and Practice, the Pythonic Way* | ⚪ Planned |
| 07 | Docker | Poulton — *Docker Deep Dive* | ⚪ Planned |
| 08 | Data engineering | *Practical Data Engineering*; *Learning Spark 2e* | ⚪ Planned |
| 09 | ML system design and MLOps | Harvard *Machine Learning Systems*; *Made With ML* | ⚪ Planned |
| 10 | AWS | AWS docs and workshops | ⚪ Planned |
| 11 | Deep learning and NLP | Prince — *Understanding Deep Learning*; Hugging Face LLM Course | ⚪ Planned |
| 12 | LLM foundations | Raschka — *Build a Large Language Model (From Scratch)* | ⚪ Planned |
| 13 | LLM applications (RAG, agents, evals) | Anthropic courses and cookbooks; *llm-course* | ⚪ Planned |
| 14 | LLMOps | Huyen — *AI Engineering* | ⚪ Planned |
| 15 | Claude and Claude Code | Official docs; *learn-claude-code* | ⚪ Planned |
| 16 | Portfolio projects | Four capstones (below) | ⚪ Planned |

Detailed progress: [`progress.md`](progress.md) · Full plan: [`learning-plan.md`](learning-plan.md)

### Capstone projects (planned)

1. **Data warehouse + automation** — layered SQL warehouse on a public e-commerce dataset, scheduled loads, data tests.
2. **Demand forecasting + campaign impact** — hierarchical retail forecasting and causal measurement of a campaign.
3. **Forecasting in production** — Docker, dbt, Airflow, MLflow, FastAPI, deployment and monitoring on AWS.
4. **LLM assistant** — RAG and tool use with the Claude API, evaluation suite, tracing and cost monitoring.

## Repository layout

| Folder | Contents |
| --- | --- |
| `00-vscode-and-tools/` | Hands-on lessons: editor, terminal, Python, Git, GitHub, Claude Code |
| `05-linux-shell-git/` | Linux, shell scripting, Git, GitHub in depth |
| `01-python/` | Practical Python, Python Mastery, Python Data Science Handbook |
| `02-sql/` | SQL with DuckDB on public data |
| `03-statistics-and-causal/` | Statistics and causal inference |
| `04-machine-learning/` | Classical ML (ISLP, Géron ch. 1–9) |
| `06-time-series/` | Forecasting (FPP) |
| `07-docker-and-kubernetes/` | Containers |
| `08-data-engineering/` | Pipelines, warehousing, Spark, orchestration |
| `09-mlops-and-ml-system-design/` | ML system design, MLOps |
| `10-aws/` | AWS for data and ML |
| `11-deep-learning-and-nlp/` | Deep learning and NLP (Géron ch. 10–19, UDL) |
| `12-llm-foundations/` | LLMs from scratch (Raschka) |
| `13-llm-applications/` | Prompting, RAG, tools, agents, MCP |
| `14-llmops/` | Evaluation, monitoring, cost |
| `15-claude-code/` | Claude Code, Anthropic Academy |
| `16-portfolio-projects/` | Capstone projects |
| `interview-practice/` | SQL/Python live coding, concepts, cases, mocks |
| `tools/` | Small helper scripts |

Each lesson folder: `practice.py` (exercises and my solutions, `# %%` cells), `notes.md` (key ideas, errors and fixes).

## Getting started

```bash
python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt
```

## Content and licenses

- My code in this repository is under the [MIT License](LICENSE); my notes are under CC BY 4.0.
- Exercises adapted from David Beazley's *Practical Python* and *Python Mastery* are restated in my own words and remain under the courses' [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) license. The sample data in `01-python/01-practical-python/Work/Data/` comes from *Practical Python* (CC BY-SA 4.0).
- No book text, book translations, paid course material or platform question text is published here; sources are credited and linked.

## About me

Data scientist and data engineer with 9 years in industrial AI, predictive maintenance and customer analytics, now building toward LLMOps and AI engineering. [GitHub](https://github.com/Esinsy) · [LinkedIn](https://www.linkedin.com/in/esinscomak/) · [ORCID](https://orcid.org/0009-0008-7007-6496)
