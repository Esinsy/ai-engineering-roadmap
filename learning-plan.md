# Learning plan: overview

Goal: a strong technical foundation and portfolio for **AI Engineer / AI Data Engineer (+ Forward Deployed Engineer)** roles in Germany, the UK, Ireland and the Netherlands, with a rock-solid Python, SQL, analytics and ML core.

The ordered plan itself (98 steps, ~9 months at ~6 h/day, no dates) lives in [`progress.md`](progress.md) → *Study sequence*. This file only explains its shape. If the two ever disagree, `progress.md` wins.

## The five groups

| Group | Steps | What it builds |
|---|---|---|
| A. Claude and LLMs first | 1–15 | Claude Code, Claude API, prompting, evals, tool use, first Python/SQL/Linux steps, Huyen ch. 1–2 and 5 |
| B. Python, SQL, statistics, visualization | 16–42 | Practical Python, McKinney, NumPy/pandas drills, SQL S1–S6 with business cases, Think Stats, Storytelling with Data, Git, Docker, AWS 1, production Python |
| C. ML, DL, LLM internals, RAG | 43–69 | Géron, Molnar (interpretation), Raschka, RAG techniques, evals, guardrails, Bedrock → Project 1 |
| D. Agents, data engineering, AWS | 70–93 | LangGraph, Claude Agent SDK, MCP, DDIA, Konieczny, dbt, Airflow, Spark/Databricks, AWS data and serving → Projects 2 and 3 |
| E. Interview | 94–98 | DE and AI/ML interview question banks, system design, cases and STAR stories, mocks |

## Why this order

- **Claude and LLMs first:** the target roles are AI roles, so I first see how Claude does the work I used to do by hand, then build the foundations underneath.
- **Core skills to the end, mixed in:** Python, SQL and statistics steps alternate with other topics, so a dry stretch never lasts long, but every source is finished completely.
- **Prerequisites before every step:** McKinney before the statistics chapters that use it, Géron's PyTorch chapter before Raschka, Huyen's RAG chapter before RAG techniques. Claude checks this before each step.
- **Nothing is skipped:** every chapter, lesson, notebook and bonus folder of every chosen source is in [`notes/checklists/`](notes/checklists/).
- **Practice closes a step:** StrataScratch, DataInterview and Kaggle questions after each step (`/gate`), logged in [`platform-practice/`](platform-practice/).

## Projects

| Project | Opens after | Delivered at |
|---|---|---|
| P1 — Measured RAG assistant | step 50 | step 55 |
| P2 — Agent with an MCP server, deployed on AWS | step 73 | step 76 |
| P3 — Documents → vectors pipeline (dbt, Airflow, Databricks), feeds P1 | step 81 | step 92 |

## Sources

One source per topic, no overlaps, books and GitHub repos only. The full table is in `.claude/skills/feynman-teacher/references/sequence-and-sources.md`; the short version:

Practical Python · McKinney, *Python for Data Analysis* 3e · numpy-100, pandas_exercises · *Storytelling with Data* · Think Stats 3e · Géron, *Hands-On ML* (Scikit-Learn & PyTorch) · Molnar, *Interpretable ML* · Raschka, *Build a LLM from Scratch* · Huyen, *AI Engineering* · Anthropic courses, Claude cookbooks, Claude docs · RAG_Techniques, evals-skills, LangChain Academy · DDIA 2e · Konieczny, *Data Engineering Design Patterns* · TLCL, Pro Git · docker-curriculum · AWS docs and Bedrock workshop · AIMLInterviews, DE interview questions.

Parked (kept, hidden in VS Code, not in this plan): Python Mastery, Python Data Science Handbook, ISLP, causal inference, time series, the MLOps book, Understanding Deep Learning, Karpathy video, Kubernetes, KodeKloud courses, GitHub in depth.

## Folder tree (active folders)

```
ai-engineering-roadmap/
├── 00-vscode-and-tools/      Stage 0 (done)
├── 01-python/                Practical Python · production Python · McKinney · visualization and storytelling
├── 02-sql/                   SQL S1–S6, SQL from Python, warehouse project
├── 03-statistics-and-causal/ Think Stats
├── 04-machine-learning/      Géron ch. 1–9 · Molnar
├── 05-linux-shell-git/       TLCL · Pro Git
├── 07-docker-and-kubernetes/ Docker
├── 08-data-engineering/      DDIA · Konieczny · dbt · Airflow · Spark · pipeline project
├── 10-aws/                   IAM/S3 → Bedrock → serving → data lake → SageMaker
├── 11-deep-learning-and-nlp/ Géron ch. 10–19
├── 12-llm-foundations/       Raschka
├── 13-llm-applications/      orientation · prompting · Claude API · recipes · RAG · agents and MCP · production
├── 14-llmops/                Huyen · evals · fine-tuning · cost
├── 15-claude-code/           claude-code-lab
├── 16-portfolio-projects/    P1–P3
├── interview-practice/       sql · python · system-design · behavioral · mock
├── platform-practice/        StrataScratch, DataInterview, Kaggle solutions + weekly reports
├── notes/                    checklists · commands · glossary · teacher errata
└── progress.md · learning-plan.md · study-guide.md · CLAUDE.md
```
