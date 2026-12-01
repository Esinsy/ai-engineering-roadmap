# Progress

Tracking is by topic, not by week. The next topic is the first unchecked item in the list.
If you do a topic out of order or skip it via a quiz, still mark it and add a note.

Marks: `[ ]` not started · `[~]` in progress · `[x]` done · `[-]` skipped (passed the quiz or not needed)

Lesson-level detail lives in each folder's `README.md`. Mark items here at course/path/chapter level.

## Order (chosen)

The 16-week sprint below sets the order now; the phases are the long-term map. Strong core first, then the rest. `/teach next` follows this order; I say "bu bölümü geçelim" for anything I already know and it is skipped (`[-]`).

**Phase 1 — core muscles (Python, SQL, statistics, ML) + StrataScratch**
1. 01 Python — Practical Python → Python Data Science Handbook (NumPy, pandas, Matplotlib). StrataScratch Python/pandas questions after each group (target: 40+).
2. 02 SQL — basics to window functions and the warehouse project. StrataScratch SQL after each group (target: 100+).
3. 03 Statistics and causal inference — taught through Python: simulate and compute every idea in `practice.py` before the formula. StrataScratch statistics questions.
4. 04 Machine learning — taught through Python (scikit-learn, NumPy from scratch). Interview ML coding + concept questions.
Topic projects of 01–04. Capstone 1 (warehouse + automation) after 05.4 shell scripting, at the start of Phase 2.

**Phase 2 — engineering:** 05 Linux, shell, Git (incl. GitHub in depth) → 06 Time series → 07 Docker → 08 Data engineering → 09 MLOps → 10 AWS.

**Phase 3 — deep learning and LLMs:** 11 → 12 → 13 → 14 → 15, then capstones 3–4.

## 16-week sprint (current plan)

Goal: a strong technical core and a GitHub portfolio for AI Data Scientist / AI Data Engineer / AI-ML Engineer roles, while applying for jobs. ~20–25 h/week. **ML before data engineering.** `/plan` shows where I am; `/pause` and `/resume` handle interviews (dates shift). How Claude runs it: `.claude/skills/feynman-teacher/references/plan-and-books.md`.

Status: active

| Week | Dates | Focus | Sources | Done when |
|---|---|---|---|---|
| 1 | Nov 30 – Dec 6 | Python core: Practical Python ch. 1–2 | practical-python | ch. 1–2 exercises; first katas (CSV, dict counting) |
| 2 | Dec 7 – 13 | Python: ch. 3 (functions, modules), ch. 6.1–6.2 (generators), ch. 8.1 (pytest); pandas start | practical-python, PDSH ch. 3, pandas_exercises 01–02 | `report.py` works with tests; 10 pandas exercises |
| 3 | Dec 14 – 20 | NumPy + pandas in depth (groupby, merge, pivot, time series basics); SQL basics → joins | PDSH ch. 2–3, numpy-100 (1–40), pandas_exercises 03–09; topic 02 | 15 StrataScratch pandas (easy/medium) |
| 4 | Dec 21 – 27 | SQL: CTEs, window functions, date logic; statistics through simulation (distributions, CLT, CI, A/B test) | topic 02, Think Stats 3e | 25 StrataScratch SQL; bootstrap + A/B test katas |
| 5 | Dec 28 – Jan 3 | ML: Géron ch. 1–2, end-to-end project, scikit-learn `Pipeline` | handson-mlp 01–02 (+ book) | pipeline on a new dataset from scratch |
| 6 | Jan 4 – 10 | ML: ch. 3 classification metrics, ch. 4 training models (GD, regularization from scratch) | handson-mlp 03–04 | NumPy GD + Ridge from scratch; metrics kata |
| 7 | Jan 11 – 17 | ML: ch. 5–6 trees and ensembles, ch. 7 dimensionality reduction (light); Practical Python ch. 9 packages | handson-mlp 05–07, practical-python | Géron ch. 2–7 mastery check |
| 8 | Jan 18 – 24 | **Project 1:** ML service — training pipeline, MLflow tracking, FastAPI endpoint, tests, Docker, README | Made-With-ML (reference) | repo public, README with results and business summary |
| 9 | Jan 25 – 31 | DE: Docker, Postgres, data modelling (star schema) | Practical Data Engineering, DE zoomcamp | ingestion into Postgres in Docker |
| 10 | Feb 1 – 7 | DE: dbt (models, tests, docs) | Practical DE, dbt docs | dbt project with tests |
| 11 | Feb 8 – 14 | DE: Airflow 3 + data quality; **Project 2** start. LLM: Claude API basics | Practical DE, Airflow docs, claude-cookbooks | DAG runs end to end |
| 12 | Feb 15 – 21 | **Project 2** finish (ingest → dbt → orchestrate → quality → dashboard); embeddings | DE zoomcamp, claude-cookbooks | repo public with architecture diagram |
| 13 | Feb 22 – 28 | RAG: chunking, embeddings, pgvector, retrieval quality | RAG_Techniques, llm-course | retrieval eval (recall@k) on my own data |
| 14 | Mar 1 – 7 | Tool use, MCP, evals | claude-cookbooks, Anthropic Academy | eval set + score report |
| 15 | Mar 8 – 14 | **Project 3:** RAG/agent app with evals; AWS basics (S3, IAM, ECR, Lambda) | — | repo public, deployed or deployable |
| 16 | Mar 15 – 21 | PySpark / Databricks Free Edition week; portfolio polish (pins, READMEs, profile) | introduction-to-pyspark, Spark docs | Spark notebook project; profile updated |

Cases (business/analytics/system design) start gradually after Project 1 (≈ week 8), 1–2 a month, when I choose.

Pause log:
- (none yet)

### Purchases

| Book | Buy by | Reminder |
|---|---|---|
| Géron, Hands-On ML with Scikit-Learn and PyTorch (2025) — DRM e-book or O'Reilly subscription | week 5 | week 4 |
| Practical Data Engineering (Leanpub, DRM-free PDF → `08-data-engineering/_books/`) | week 9 | week 8 |

### Book mastery

A chapter is done when: key code written from scratch · end-of-chapter exercises solved · one interview question answered · its common snippet is a kata.

| Book / repo | Chapters done | % | Mastery check |
|---|---|---|---|
| Practical Python | 0 / 9 | 0% | — |
| Python Data Science Handbook (ch. 2–4) | 0 / 3 | 0% | — |
| Think Stats 3e (selected) | 0 / 6 | 0% | — |
| Géron, Hands-On ML (ch. 1–7) | 0 / 7 | 0% | — |
| Practical Data Engineering | 0 / — | 0% | — |

### Park list (after the sprint, or when a job needs it)

Python Mastery · ISLP · causal inference (Facure) · the full Linux book (TLCL beyond the basics) · Kubernetes · deep learning (UDL, Géron ch. 9+) and LLMs from Scratch (Raschka) · time series · AWS certification. These folders are hidden in VS Code by `.vscode/settings.json` (focus view); nothing is deleted.

## Stage 0: VS Code and tools (`00-vscode-and-tools/`)

Taught hands-on by Claude Code (`teach 0.1` …). Do this first.

- [x] `01-the-window/` — 0.1 The VS Code window: your desk (10 steps)
- [x] `02-files-and-explorer/` — 0.2 Files and folders in the Explorer (8 steps)
- [x] `03-editor-and-tabs/` — 0.3 The editor, tabs and editor groups (8 steps)
- [x] `04-editing-text/` — 0.4 Editing text fast (9 steps)
- [x] `05-command-palette-and-navigation/` — 0.5 Command Palette and moving around (5 steps)
- [x] `06-settings-themes-extensions/` — 0.6 Settings, themes, extensions and shortcuts (5 steps)
- [x] `07-terminal-panel/` — 0.7 The terminal inside VS Code (8 steps)
- [x] `08-running-python/` — 0.8 Four ways to run Python (6 steps)
- [x] `09-python-extension/` — 0.9 The Python extension in depth (7 steps)
- [x] `10-git-in-vscode/` — 0.10 Git inside VS Code (7 steps)
- [x] `11-github/` — 0.11 GitHub: what it is, and your repo online (9 steps)
- [x] `12-github-copilot/` — 0.12 GitHub Copilot (6 steps)
- [x] `13-claude-code/` — 0.13 Claude Code inside VS Code (6 steps)
- [~] `14-course-workflow/` — 0.14 How a course lesson works (5 steps) — done live in the next Practical Python lesson (`teach 1.1`)

## Stage 1: Topic 01 Python (Phase 1). Topic 05 Linux, shell and Git is listed here but done in Phase 2

### Topic 01 Python: Practical Python, David Beazley (`01-python/01-practical-python/`)

Taught by Claude Code: `teach <lesson>` → exercises in `practice.py` and `Work/` → `check` → `done`. Lesson-level checklist in each section's `README.md`.

- [~] 1. Introduction to Python — 7 lessons, 33 exercises · `01-introduction-to-python/`
- [ ] 2. Working with Data — 7 lessons, 26 exercises · `02-working-with-data/`
- [ ] 3. Program Organization — 6 lessons, 18 exercises · `03-program-organization/`
- [ ] 4. Classes and Objects — 4 lessons, 11 exercises · `04-classes-and-objects/`
- [ ] 5. The Inner Workings of Python Objects — 2 lessons, 8 exercises · `05-the-inner-workings-of-python-objects/`
- [ ] 6. Generators — 4 lessons, 15 exercises · `06-generators/`
- [ ] 7. A Few Advanced Topics — 5 lessons, 11 exercises · `07-a-few-advanced-topics/`
- [ ] 8. Testing, Logging, and Debugging — 3 lessons, 4 exercises · `08-testing-logging-and-debugging/`
- [ ] 9. Packages — 3 lessons, 5 exercises · `09-packages/`

Earlier work (before switching to Practical Python): `01-python/01-practical-python/Work/early-practice/`.

### Topic 05 Linux, shell and Git (`05-linux-shell-git/`) — Phase 2

The Linux Command Line (Shotts) + Pro Git; KodeKloud labs as extra practice after each group.

- [ ] 05.1 Learning the shell — TLCL ch. 1–10 · `01-learning-the-shell/` (lab: KodeKloud Linux Basics)
- [ ] 05.2 Configuration and environment — TLCL ch. 11–13 · `02-configuration-and-environment/`
- [ ] 05.3 Common tasks and tools — TLCL ch. 14, 16–21 · `03-common-tasks-and-tools/`
- [ ] 05.4 Writing shell scripts — TLCL ch. 24–35 · `04-writing-shell-scripts/` (lab: KodeKloud Shell Scripts)
- [ ] 05.5 Git in depth — Pro Git ch. 1–3, 6 · `05-pro-git/` (lab: KodeKloud GIT for Beginners)

### Side lane

- [ ] Claude 101 — Anthropic Academy · `15-claude-code/anthropic-academy/01-claude-101/`

### GitHub in depth (`05-linux-shell-git/github-in-depth/`) — after 05.5 (lane B)

Theory + practice, `teach G.1` … Each lesson uses your real repo plus a GitHub Skills exercise (private, delete after).

- [ ] G.1 How Git talks to GitHub: remotes and sign-in · `01-remotes-and-authentication/`
- [ ] G.2 Markdown and a README that sells the work · `02-markdown-and-readme/`
- [ ] G.3 Branches and pull requests · `03-branches-and-pull-requests/`
- [ ] G.4 Reviewing pull requests · `04-reviewing-pull-requests/`
- [ ] G.5 Merge conflicts · `05-merge-conflicts/`
- [ ] G.6 Fixing mistakes and leaked secrets · `06-fixing-history-and-secrets/`
- [ ] G.7 Issues, milestones and Projects · `07-issues-and-projects/`
- [ ] G.8 GitHub Actions CI — **only after Practical Python ch. 8 (testing)** · `08-github-actions-ci/`
- [ ] G.9 Releases, Pages and a professional profile · `09-releases-pages-and-profile/`

## Stage 2: Python for data (NumPy, pandas, Matplotlib) + Claude Code basics + Docker

- [ ] Python Data Science Handbook — 2. NumPy (9 sections) · `01-python/03-python-data-science-handbook/02-numpy/`
- [ ] Python Data Science Handbook — 3. Pandas (12 sections) · `01-python/03-python-data-science-handbook/03-pandas/`
- [ ] Python Data Science Handbook — 4. Matplotlib and Seaborn (13 sections) · `01-python/03-python-data-science-handbook/04-matplotlib-and-seaborn/`
- [ ] Python Data Science Handbook — 1. Jupyter and IPython (optional; 1.6–1.7 recommended) · `01-python/03-python-data-science-handbook/01-jupyter-and-ipython/`
- [ ] Claude Code 101 — Anthropic Academy · `15-claude-code/anthropic-academy/02-claude-code-101/`
- [ ] Claude Code For Beginners: Introduction → Working with Claude Code (modules 1–3) — KodeKloud · `15-claude-code/kodekloud-claude-code/`
- [ ] Lab: CLAUDE.md and permission modes · `15-claude-code/claude-code-lab/01-claude-md/`, `02-permissions-and-plan-mode/`
- [ ] Claude Code For Beginners: Code Review (module 4) — KodeKloud · `15-claude-code/kodekloud-claude-code/`
- [ ] Docker Training Course for the Absolute Beginner — KodeKloud · `07-docker-and-kubernetes/kodekloud-docker/`
- [ ] Mini project: end-to-end EDA (with a `Dockerfile`) · `16-portfolio-projects/01-eda-project/`

## Stage 3: Classical ML (Géron Chapters 1–9) + skills and subagents

Book: `04-machine-learning/hands-on-ml/`
- [ ] Prerequisites (NumPy, Matplotlib, Pandas, linear algebra, calculus) — as needed · `00-prerequisites/`
- [ ] Chapter 1: The Machine Learning Landscape
- [ ] Chapter 2: End-to-End Machine Learning Project
- [ ] Chapter 3: Classification
- [ ] Introduction to agent skills — Anthropic Academy + Lab `03-skills/`
- [ ] Chapter 4: Training Models
- [ ] Chapter 5: Decision Trees
- [ ] Chapter 6: Ensemble Learning and Random Forests
- [ ] Introduction to subagents — Anthropic Academy + Lab `04-subagents/`
- [ ] Chapter 7: Dimensionality Reduction
- [ ] Chapter 8: Unsupervised Learning Techniques
- [ ] Appendix C: Support Vector Machines (can also follow Chapter 5)
- [ ] Chapter 9: Introduction to Artificial Neural Networks
- [ ] Python Data Science Handbook — 5. Machine Learning (optional second view on Géron 1–9) · `01-python/03-python-data-science-handbook/05-machine-learning-with-scikit-learn/`

## Stage 4: Deep learning and PyTorch (Géron 10–13) + LLM foundations + hooks

- [ ] Chapter 10: Building Neural Networks with PyTorch
- [ ] Appendix A: Autodiff
- [ ] Chapter 11: Training Deep Neural Networks
- [ ] Karpathy — Intro to Large Language Models · `12-llm-foundations/01-foundations/01-karpathy-intro-to-llms/`
- [ ] Prompt Engineering 101 — KodeKloud · `13-llm-applications/kodekloud-prompt-engineering/`
- [ ] Chapter 12: Deep Computer Vision Using CNNs
- [ ] Chapter 13: Processing Sequences Using RNNs and CNNs
- [ ] Claude Code For Beginners: Security Auditing + Advanced Features (modules 5–6) — KodeKloud · `15-claude-code/kodekloud-claude-code/`
- [ ] Loop Engineering — KodeKloud · `15-claude-code/kodekloud-loop-engineering/`
- [ ] Lab: hooks · `15-claude-code/claude-code-lab/05-hooks/`
- [ ] Claude Code in Action — Anthropic Academy · `15-claude-code/anthropic-academy/05-claude-code-in-action/`

## Stage 5: Building an LLM from scratch (Raschka) + Claude API + MCP

Book: `12-llm-foundations/02-llms-from-scratch/`
- [ ] Setup
- [ ] Appendix A: Introduction to PyTorch (go fast after Géron Chapter 10)
- [ ] Chapter 1: Understanding Large Language Models
- [ ] Chapter 2: Working with Text Data
- [ ] Chapter 3: Coding Attention Mechanisms
- [ ] Building with the Claude API — Anthropic Academy · `15-claude-code/anthropic-academy/06-building-with-the-claude-api/`
- [ ] Chapter 4: Implementing a GPT Model from Scratch
- [ ] Introduction to Model Context Protocol — Anthropic Academy · `15-claude-code/anthropic-academy/07-introduction-to-model-context-protocol/`
- [ ] MCP For Beginners — KodeKloud · `13-llm-applications/kodekloud-mcp/` + Lab `06-mcp/`
- [ ] Chapter 5: Pretraining on Unlabeled Data
- [ ] Appendix D: Adding Bells and Whistles to the Training Loop
- [ ] Chapter 6: Finetuning for Text Classification
- [ ] Chapter 7: Finetuning to Follow Instructions
- [ ] Appendix E: Parameter-efficient Finetuning with LoRA
- [ ] Appendix B: References and Further Reading (reading list)

## Stage 6: Advanced deep learning (Géron 14–19) + agents + portfolio

- [ ] Chapter 14: NLP with RNNs and Attention
- [ ] Chapter 15: Transformers for NLP and Chatbots
- [ ] Appendix D (Géron): Relative Positional Encoding
- [ ] Chapter 16: Vision and Multimodal Transformers
- [ ] Chapter 17: Speeding Up Transformers
- [ ] Appendix B (Géron): Mixed Precision and Quantization
- [ ] AI Agents Fundamentals — KodeKloud · `13-llm-applications/kodekloud-ai-agents/`
- [ ] Lab: plugins and headless · `15-claude-code/claude-code-lab/07-plugins/`, `08-headless-and-automation/`
- [ ] Kubernetes for the Absolute Beginners — KodeKloud (optional) · `07-docker-and-kubernetes/kodekloud-kubernetes/`
- [ ] Portfolio project (with evals) · `16-portfolio-projects/02-portfolio-llm-assistant/`
- [ ] Chapter 18: Autoencoders, GANs, and Diffusion Models
- [ ] Chapter 19: Reinforcement Learning
- [ ] Appendix E (Géron): State-Space Models · Appendix F: Other Popular NN Architectures

## Stage 7: Advanced Python Mastery — David Beazley (`01-python/02-python-mastery/`)

Start any time after Stage 2; it deepens how Python itself works (objects, descriptors, decorators, metaclasses, generators, coroutines, packages). Same teacher loop.

- [ ] 1. Python Review — 6 exercises · `02-python-review/` (optional if Practical Python is done)
- [ ] 2. Idiomatic Data Handling — 6 exercises · `02-idiomatic-data-handling/`
- [ ] 3. Classes and Objects — 8 exercises · `03-classes-and-objects/`
- [ ] 4. Inside Python Objects — 4 exercises · `04-inside-python-objects/`
- [ ] 5. Functions, Errors, and Testing — 6 exercises · `05-functions-errors-and-testing/`
- [ ] 6. Working with Code — 5 exercises · `06-working-with-code/`
- [ ] 7. Metaprogramming — 6 exercises · `07-metaprogramming/`
- [ ] 8. Iterators, Generators, and Coroutines — 6 exercises · `08-iterators-generators-and-coroutines/`
- [ ] 9. Modules and Packages — 4 exercises · `09-modules-and-packages/`

## Where I got stuck

-

## What I learned (1–3 bullets per session)

-

## Topic map (16 topics)

Planned topics get lesson folders when they start. Status: ⚪ planned · 🟡 in progress · ✅ done

| # | Topic | Folder | Status |
|---|---|---|---|
| 00 | VS Code and tools | `00-vscode-and-tools/` | 🟡 |
| 01 | Python | `01-python/` | 🟡 |
| 02 | SQL | `02-sql/` | ⚪ |
| 03 | Statistics and causal inference | `03-statistics-and-causal/` | ⚪ |
| 04 | Classical ML | `04-machine-learning/` | ⚪ |
| 05 | Linux, shell, Git, GitHub | `05-linux-shell-git/` | ⚪ (Phase 2) |
| 06 | Time series | `06-time-series/` | ⚪ |
| 07 | Docker and Kubernetes | `07-docker-and-kubernetes/` | ⚪ |
| 08 | Data engineering | `08-data-engineering/` | ⚪ |
| 09 | ML system design and MLOps | `09-mlops-and-ml-system-design/` | ⚪ |
| 10 | AWS | `10-aws/` | ⚪ |
| 11 | Deep learning and NLP | `11-deep-learning-and-nlp/` | ⚪ |
| 12 | LLM foundations | `12-llm-foundations/` | ⚪ |
| 13 | LLM applications | `13-llm-applications/` | ⚪ |
| 14 | LLMOps | `14-llmops/` | ⚪ |
| 15 | Claude Code | `15-claude-code/` | ⚪ |
| 16 | Portfolio projects | `16-portfolio-projects/` | ⚪ |
| — | Interview practice (runs alongside) | `interview-practice/` | ⚪ |
