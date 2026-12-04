# AI Learning — Data Science, ML Engineering & AI Engineering

> **Study order with every link:** [`STUDY-ORDER.md`](STUDY-ORDER.md) — work top to bottom.

![status](https://img.shields.io/badge/status-active-brightgreen) ![focus](https://img.shields.io/badge/focus-DS%20%C2%B7%20MLOps%20%C2%B7%20LLMOps-blue) ![method](https://img.shields.io/badge/method-Feynman%20%2B%20Claude%20Code-orange)

A public, structured learning journey by a data scientist and data engineer with 9 years of industry experience (industrial AI, predictive maintenance, MLOps), deepening into **production ML, data engineering and AI/LLM engineering**. Every topic is studied from a primary book or open-source course, practiced hands-on, tested with interview-style problems, and closed with a portfolio project.

## How I learn

- **One source per topic, lesson by lesson.** A book or a high-quality open course is split into lessons; each lesson has its own folder with practice code and notes.
- **Feynman method, AI-assisted.** [Claude Code](https://docs.claude.com/en/docs/claude-code/overview) acts as a tutor: everyday analogy → where it stops → precise version → a tiny hands-on try → real-world business case → practice. The teaching rules are versioned in this repo ([`CLAUDE.md`](CLAUDE.md), [`.claude/skills/feynman-teacher/`](.claude/skills/feynman-teacher/)).
- **I write the code.** Exercises, interview problems and projects are solved by me; the AI reviews, gives hints and never writes solutions.
- **Interview-ready practice.** Each step ends with StrataScratch, DataInterview and Kaggle problems, plus concept questions, case and system-design rehearsals, and STAR write-ups.
- **Readings.** Papers, engineering blogs and newsletters per topic, with notes in `reading-notes.md`.

## Roadmap and progress

The plan is one ordered sequence of 98 steps in five groups (details in [`progress.md`](progress.md), overview in [`learning-plan.md`](learning-plan.md)). Target roles: AI Engineer, AI Data Engineer, Forward Deployed Engineer.

| Group | Steps | Main sources | Status |
| --- | --- | --- | --- |
| 0. VS Code and developer tools | Stage 0 | Hands-on lessons with Claude Code | 🟢 Done |
| A. Claude and LLMs first | 1–15 | Claude Code and Claude API docs; Anthropic courses; Practical Python; SQL; Huyen — *AI Engineering* | 🟡 Started |
| B. Python, SQL, statistics, visualization | 16–42 | Beazley — *Practical Python*; McKinney — *Python for Data Analysis*; Downey — *Think Stats 3e*; Knaflic — *Storytelling with Data*; Shotts — *TLCL*; *Pro Git*; Docker; AWS | ⚪ Planned |
| C. ML, deep learning, LLM internals, RAG | 43–69 | Géron — *Hands-On ML (Scikit-Learn & PyTorch)*; Molnar — *Interpretable ML*; Raschka — *Build a LLM (From Scratch)*; RAG_Techniques; evals; Bedrock | ⚪ Planned |
| D. Agents, data engineering, AWS | 70–93 | LangGraph; Claude Agent SDK; MCP; Kleppmann — *DDIA 2e*; Konieczny — *Data Engineering Design Patterns*; dbt; Airflow; Spark/Databricks; AWS | ⚪ Planned |
| E. Interview | 94–98 | AIMLInterviews; DE interview questions; system design; STAR; mocks | ⚪ Planned |

Practice after every step: StrataScratch, DataInterview and Kaggle, with my solutions and weekly reports in [`platform-practice/`](platform-practice/).

### Portfolio projects (planned)

1. **P1 — Measured RAG assistant** — hybrid search, eval report, tracing, FastAPI.
2. **P2 — Agent with an MCP server** — Docker, deployed on AWS.
3. **P3 — Documents → vectors pipeline** — dbt, Airflow, Databricks; feeds P1.

## Repository layout

| Folder | Contents |
| --- | --- |
| `00-vscode-and-tools/` | Hands-on lessons: editor, terminal, Python, Git, GitHub, Claude Code |
| `01-python/` | Practical Python, production Python, Python for Data Analysis, visualization and storytelling |
| `02-sql/` | SQL from basics to analytical patterns, SQL from Python, warehouse project |
| `03-statistics-and-causal/` | Statistics (Think Stats) |
| `04-machine-learning/` | Classical ML (Géron ch. 1–9), interpretable ML (Molnar) |
| `05-linux-shell-git/` | Linux command line, shell scripting, Git |
| `07-docker-and-kubernetes/` | Containers |
| `08-data-engineering/` | Data-intensive systems, design patterns, dbt, Airflow, Spark, pipeline project |
| `10-aws/` | AWS for data, ML and generative AI |
| `11-deep-learning-and-nlp/` | Deep learning (Géron ch. 10–19) |
| `12-llm-foundations/` | LLMs from scratch (Raschka) |
| `13-llm-applications/` | Prompting, Claude API, RAG, agents, MCP, production |
| `14-llmops/` | Evaluation, fine-tuning, inference, cost |
| `15-claude-code/` | Claude Code lab |
| `16-portfolio-projects/` | Portfolio projects |
| `interview-practice/` | SQL/Python, system design, behavioral, mocks |
| `platform-practice/` | StrataScratch, DataInterview, Kaggle solutions and weekly reports |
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
