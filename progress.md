# Progress

Tracking follows the **Study sequence** below: the next step is the first one not marked `[x]` or `[-]`. Every chapter of every source is listed in `notes/checklists/`.

Marks: `[ ]` not started · `[~]` in progress · `[x]` done · `[-]` skipped (passed the quiz or not needed)

Lesson-level detail lives in each folder's `README.md` and in `notes/checklists/`.

## Study sequence (current plan)

Goal: AI Engineer / AI Data Engineer (+ FDE) with a strong Python, SQL, analytics and ML core. ~6 h/day, 7 days a week, about 9 months. No dates: when something slips, the order stays the same.

**How it works**
- One ordered list. `/plan` shows the next step; `/teach next` opens it. I set my own time and may say "bunu sonra yapalım" to move a step later.
- **Nothing is skipped.** Every chapter, lesson, notebook and bonus folder of every study source is in a checklist in [`notes/checklists/`](notes/checklists/) (generated from the real sources by `tools/make_checklists.py`). The Claude Code, Agent SDK and Claude API web docs are in [`notes/checklists/claude-docs.md`](notes/checklists/claude-docs.md), each page mapped to its step. A step lists which checklist items it covers; Claude ticks them.
- **Prerequisite check before every step:** Claude confirms that everything the chapter uses has been taught. A small gap gets a 10–15 minute bridge; a big gap moves the needed step forward.
- **A step is done when:** I wrote the key code from scratch, solved the source's exercises, and passed the platform check (`/gate`, ≥ 80 % of the suggested questions solved without hints).
- **Business case** in every SQL, Python, statistics and ML step: stakeholder question → my code and chart → Claude's interpretation and business summary (`business-case.md` in the lesson folder).
- **Platform practice** after each step: StrataScratch, DataInterview, Kaggle suggestions; solutions go to [`platform-practice/`](platform-practice/). Weekly report in `platform-practice/weekly-reports/`.

Marks: `[ ]` not started · `[~]` in progress · `[x]` done (gate passed) · `[-]` moved/skipped on my request

### A. Claude and LLMs first

- [~] **1. Claude Code workflow** — `15-claude-code/claude-code-lab/` 01–04 + checklist `claude-cookbooks`: *coding*, *skills*
- [ ] **2. Claude API fundamentals** — checklist `anthropic-courses`: *Anthropic api fundamentals* · `13-llm-applications/02-claude-api/`
- [~] **3. Practical Python ch. 1** (1.1 done) — checklist `practical-python`: *Introduction* · `01-python/01-practical-python/`
- [ ] **4. Prompt engineering tutorial, ch. 0–5** — checklist `anthropic-courses`: *Prompt engineering interactive tutorial* (first half) · `13-llm-applications/01-prompt-engineering/`
- [ ] **5. SQL S1 — basics, aggregation, joins** + business case — Software Carpentry SQL (02.1–02.2) · `02-sql/01-basic-queries/`, `02-sql/02-joins-and-aggregation/` · StrataScratch: Filtering & Sorting, Grouping & Aggregation, Joins & Merging
- [ ] **6. Prompt engineering tutorial, ch. 6–9 + appendices** — checklist `anthropic-courses` (second half)
- [ ] **7. Practical Python ch. 2** — checklist `practical-python`: *Working with data*
- [ ] **8. Real World Prompting** — checklist `anthropic-courses`: *Real world prompting*
- [ ] **9. Linux, TLCL ch. 1–5** — checklist `tlcl` · `05-linux-shell-git/01-learning-the-shell/`
- [ ] **10. Prompt Evaluations** — checklist `anthropic-courses`: *Prompt evaluations*
- [ ] **11. SQL S2 — subqueries and CTEs** + business case · `02-sql/04-advanced-analytical-sql/` · StrataScratch: CTEs & Subqueries
- [ ] **12. Tool Use** — checklist `anthropic-courses`: *Tool use*
- [ ] **13. Orientation: my old work, rebuilt with Claude** — `13-llm-applications/00-orientation/`
- [ ] **14. Huyen ch. 1–2** — checklist `huyen` · `14-llmops/01-foundation-models/`
- [ ] **15. Huyen ch. 5 (Prompt Engineering)** — checklist `huyen` · `14-llmops/03-prompts-and-context/`

### B. Python, SQL, statistics, visualization — to the end

- [ ] **16. Practical Python ch. 3** — *Program organization*
- [ ] **17. Linux, TLCL ch. 6–10** — checklist `tlcl`
- [ ] **18. SQL S3 — window functions** + business case · StrataScratch: Window Functions & Ranking
- [ ] **19. Practical Python ch. 4** — *Classes and objects*
- [ ] **20. Git, Pro Git ch. 1–3** — checklist `progit` · `05-linux-shell-git/05-pro-git/`
- [ ] **21. Practical Python ch. 5–7** — *Inner workings, generators, advanced topics*
- [ ] **22. SQL S4 — dates and strings** + business case · StrataScratch: Date & Time, Strings
- [ ] **23. Practical Python ch. 8–9** — *Testing, logging, debugging; packages* → **Practical Python complete**
- [ ] **24. SQL from Python** — `02-sql/03-python-and-sql/`
- [ ] **25. AWS 1 — IAM, S3, CLI, boto3** — `10-aws/01-cloud-fundamentals/`, `10-aws/02-aws-from-code/`
- [ ] **26. McKinney ch. 1–4** + checklist `numpy-100` (1–50) — `01-python/05-python-for-data-analysis/`
- [ ] **27. SQL S5 — advanced patterns** (pivots, ratios, gaps-and-islands, cohorts, funnels, retention) + business case · StrataScratch: Conditional Logic & Pivots, Percentages & Ratios, Hard
- [ ] **28. Production Python** — FastAPI, Pydantic, pytest · `01-python/04-production-python/`
- [ ] **29. Docker** — checklist `docker-curriculum` (all) · `07-docker-and-kubernetes/01–04` · awesome-compose as reference
- [ ] **30. McKinney ch. 5–7** + checklist `pandas-exercises` (first third) + `numpy-100` (51–100) + business case · StrataScratch (Python): Data Cleaning & Missing Values
- [ ] **31. Think Stats ch. 0–5** — checklist `think-stats` · `03-statistics-and-causal/01-distributions/`
- [ ] **32. Claude cookbooks: tool use and capabilities** — checklist `claude-cookbooks`: *tool_use*, *capabilities* · `13-llm-applications/03-recipes/`
- [ ] **33. McKinney ch. 8** + `pandas-exercises` (second third) + business case
- [ ] **34. McKinney ch. 9 + Storytelling with Data ch. 1–5** — checklists `mckinney`, `storytelling-with-data` · `01-python/06-visualization-and-storytelling/` · StrataScratch: Visualization
- [ ] **35. Think Stats ch. 6–10** — `03-statistics-and-causal/02-relationships-and-inference/` · StrataScratch: Stats Coding
- [ ] **36. McKinney ch. 10** + `pandas-exercises` (last third) + business case (report with chart)
- [ ] **37. Storytelling with Data ch. 6–10**
- [ ] **38. SQL S6 — data modeling: warehouse project (Olist)** · `02-sql/05-warehouse-project/` · StrataScratch: job filter Data Engineer → **SQL complete**
- [ ] **39. McKinney ch. 11–13 + appendices A–B** → **McKinney complete**
- [ ] **40. Think Stats ch. 11–14** (its time-series chapter builds on McKinney ch. 11) — `03-statistics-and-causal/03-regression/` → **Think Stats complete**
- [ ] **41. Pro Git, remaining chapters** → **Pro Git complete**
- [ ] **42. AIMLInterviews: general coding chapter** — checklist `aiml-interviews`: *lc-coding* (ML coding comes in step 95, after ML)

### C. Machine learning, deep learning, LLM internals, RAG

- [ ] **43. Géron ch. 1–2** (+ math/tools notebooks as needed) + business case — checklist `geron` · `04-machine-learning/hands-on-ml/`
- [ ] **44. Claude cookbooks: multimodal, extended thinking** — checklist `claude-cookbooks`
- [ ] **45. Géron ch. 3** + business case (reading classification metrics)
- [ ] **46. Huyen ch. 6 (RAG and Agents)** — `14-llmops/03-prompts-and-context/`
- [ ] **47. Géron ch. 4**
- [ ] **48. RAG techniques, part 1 (foundations)** (embeddings come from Huyen ch. 6 and the cookbooks' embedding notebooks; Raschka ch. 2 deepens them later) — checklist `rag-techniques` (first third) + `claude-cookbooks`: *third_party* (vector stores) · `13-llm-applications/04-rag-and-vector-search/`
- [ ] **49. Géron ch. 5–6**
- [ ] **50. Evals and observability** — Huyen ch. 3–4 + checklist `evals-skills` (all) + `claude-cookbooks`: *evals*, *observability*, *tool_evaluation* · `14-llmops/02-evaluation/` → **Project 1 starts**
- [ ] **51. Géron ch. 7–8**
- [ ] **52. RAG techniques, part 2** — `rag-techniques` (second third)
- [ ] **53. Molnar, Interpretable ML: intro + interpretable models** — checklist `molnar` · `04-machine-learning/10-interpretable-ml/`
- [ ] **54. Géron ch. 9 + Appendix C (SVM)**
- [ ] **55. Guardrails and prompt injection** — `13-llm-applications/06-production/` → **Project 1 delivered**
- [ ] **56. Géron ch. 10 (PyTorch) + Appendix A (autodiff)** — `11-deep-learning-and-nlp/hands-on-ml/`
- [ ] **57. Raschka ch. 1 + Appendix A** — checklist `raschka` · `12-llm-foundations/02-llms-from-scratch/`
- [ ] **58. Molnar: local and global model-agnostic methods** (ICE, LIME, SHAP, PDP, ALE, feature importance) + business case
- [ ] **59. Géron ch. 11**
- [ ] **60. Raschka ch. 2 + all bonus folders**
- [ ] **61. AWS 2 — Bedrock: inference APIs, knowledge bases and RAG** — checklist `bedrock-workshop` (01–02) · `10-aws/06-generative-ai/`
- [ ] **62. Géron ch. 12**
- [ ] **63. RAG techniques, part 3** — `rag-techniques` (last third + evaluation)
- [ ] **64. Raschka ch. 3 + bonus folders**
- [ ] **65. Géron ch. 13–14**
- [ ] **66. Molnar: neural-network interpretation + beyond the methods + appendices** → **Molnar complete**
- [ ] **67. Raschka ch. 4 + bonus folders**
- [ ] **68. Géron ch. 15 + Appendix D**
- [ ] **69. Linux, TLCL remaining middle chapters** (configuration, common tasks) · `05-linux-shell-git/02–03`

### D. Agents, data engineering, AWS

- [ ] **70. LangGraph, modules 0–3** — checklist `langchain-academy` · `13-llm-applications/05-agents/`
- [ ] **71. DDIA ch. 1–5** — checklist `ddia` · `08-data-engineering/`
- [ ] **72. LangGraph modules 4–6 + Claude agent patterns** — `claude-cookbooks`: *patterns*, *claude_agent_sdk*, *managed_agents*
- [ ] **73. MCP** — official MCP docs + `modelcontextprotocol/python-sdk` examples · `13-llm-applications/05-agents/` → **Project 2 starts**
- [ ] **74. Raschka ch. 5 + Appendix D + bonus folders**
- [ ] **75. AWS Bedrock: agents** — `bedrock-workshop` (04)
- [ ] **76. AWS 3 — Lambda, ECR, ECS Fargate, CloudWatch, Secrets Manager + GitHub Actions** — `10-aws/05-model-serving/` → **Project 2 delivered**
- [ ] **77. Géron ch. 16–17 + Appendix B**
- [ ] **78. dbt (jaffle-shop)** — `08-data-engineering/02-modeling-and-dbt/`
- [ ] **79. Airflow** — `08-data-engineering/03-orchestration/`
- [ ] **80. Linux, TLCL shell-scripting chapters** → **TLCL complete** · `05-linux-shell-git/04-writing-shell-scripts/`
- [ ] **81. Spark: Introduction to PySpark + Learning Spark code + Databricks Free Edition** — checklist `pyspark` · `08-data-engineering/06-big-data-with-spark/`
- [ ] **82. Konieczny ch. 1–5 + pattern code** (includes a short Kafka bridge: some patterns use Kafka) — checklist `konieczny` · `08-data-engineering/01-ingestion-and-loading/`
- [ ] **83. AWS 4 — S3 data lake, Glue, Athena** — `10-aws/03-data-in-the-cloud/`
- [ ] **84. Raschka ch. 6 + Appendix E (LoRA) + bonus folders**
- [ ] **85. Konieczny ch. 6–10 + pattern code** → **Konieczny complete** · `08-data-engineering/04-reliability/`
- [ ] **86. DDIA ch. 6–10**
- [ ] **87. Géron ch. 18–19 + Appendix E** → **Géron complete**
- [ ] **88. Huyen ch. 7–8 + `claude-cookbooks`: *finetuning* + `bedrock-workshop` (03 model customization)** — `14-llmops/04-finetuning-and-data/`
- [ ] **89. Raschka ch. 7 + bonus folders + Appendices B–C** → **Raschka complete**
- [ ] **90. Huyen ch. 9–10 + `claude-cookbooks`: *cost_optimization*, *latency_optimization*, *misc* + aie-book notes** → **Huyen and cookbooks complete** · `14-llmops/05–06`
- [ ] **91. DDIA ch. 11–14 + glossary** → **DDIA complete**
- [ ] **92. Documents → vectors pipeline (docling, chunk, embed, pgvector) on Databricks** — `08-data-engineering/07-pipeline-project/` → **Project 3 delivered**
- [ ] **93. AWS 5 — SageMaker** — `10-aws/04-ml-in-the-cloud/`

### E. Interview

- [ ] **94. DE interview questions** — checklist `de-interview-questions` (all)
- [ ] **95. AIMLInterviews: ML coding, ML fundamentals, ML depth, system design, GenAI, behavioral, v3** — checklist `aiml-interviews` (rest) → **complete**
- [ ] **96. System design practice** — `interview-practice/system-design/`
- [ ] **97. Decomposition cases, client simulation, STAR stories** — `interview-practice/behavioral/` (Claude drafts, I confirm)
- [ ] **98. Mock interviews** (DataInterview) — `interview-practice/mock/`

### Projects

| Project | Opens after | What |
|---|---|---|
| P1 — Measured RAG assistant | 50 | Hybrid search, eval report, Langfuse, FastAPI · delivered at 55 |
| P2 — Agent with an MCP server | 73 | Docker, deployed on AWS · delivered at 76 |
| P3 — Documents → vectors pipeline | 81 | dbt, Airflow, Databricks, feeds P1 · delivered at 92 |

### Not in this plan (parked, hidden in VS Code, nothing deleted)

Python Mastery · Python Data Science Handbook · ISLP lesson groups · causal inference · time series · 09 MLOps book · Understanding Deep Learning (11 groups 01–07) · Karpathy video · Kubernetes · KodeKloud courses · GitHub in depth. These are separate courses, not chapters of the chosen sources.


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
