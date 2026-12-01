# Curriculum map — what to teach, from what, and how

Read the section of the current topic before every `teach`. Each topic folder's `README.md` has the lesson groups; `readings.md`, `practice.md` and `projects.md` have the rest. Book PDFs and notebooks are in the topic's `_books/` (local only).

## 01 · Python (`01-python/`)

**How to teach it:** Follow Beazley's lesson order exactly; run each snippet in the `.venv` before showing it.

**Misconceptions to catch:** Mutable default arguments; `is` vs `==`; copying lists; integer vs float division; pandas views vs copies (SettingWithCopy).

**Exercises from:** [rougier/numpy-100](https; [guipsamora/pandas_exercises](https; StrataScratch Comprehensive Python path

## 02 · SQL and data modeling (`02-sql/`)

**Sources:** Software Carpentry — Databases and SQL; DuckDB documentation

**Lesson groups:** 02.1 Basic queries · 02.2 Aggregation and joins · 02.3 Python + SQL · 02.4 Advanced analytical SQL · 02.5 Warehouse project

**How to teach it:** Run every query in DuckDB on the lesson's public dataset and show the real output; say which SQL dialect a feature belongs to.

**Misconceptions to catch:** NULL in comparisons and COUNT(col) vs COUNT(*); WHERE vs HAVING; join fan-out duplicates; RANK vs DENSE_RANK vs ROW_NUMBER; window frame defaults.

**Exercises from:** StrataScratch Comprehensive SQL path; Optional; [SQL Murder Mystery](https

## 03 · Statistics and causal inference (`03-statistics-and-causal/`)

**Sources:** Think Stats, 3rd edition (Allen Downey, 2025); Causal Inference for the Brave and True (Matheus Facure)

**Lesson groups:** 03.1 Distributions · 03.2 Relationships and inference · 03.3 Regression · 03.4 Introduction to causality · 03.5 Effects from observational data · 03.6 Heterogeneous effects

**How to teach it:** Simulate before formulas (Think Stats style); every causal claim names its identification assumption.

**Misconceptions to catch:** A p-value is not P(H0 is true); CI interpretation; correlation ≠ causation; controlling for a collider adds bias; multiple testing; PMF vs PDF.

**Exercises from:** Exercises in the Think Stats and Facure notebooks; [Seeing Theory](https

## 04 · Classical machine learning (`04-machine-learning/`)

**Sources:** An Introduction to Statistical Learning with Python (ISLP, 2023); Géron — Hands-On Machine Learning with Scikit-Learn and PyTorch (2025)

**Lesson groups:** 04.1 Fundamentals · 04.2 Regression and regularization · 04.3 Classification · 04.4 Validation · 04.5 Non-linear models · 04.6 Trees and ensembles · 04.7 Unsupervised learning · 04.8 Intro to neural networks · 04.9 Optional: survival and multiple testing

**How to teach it:** Theory from ISLP, code from Géron; always use a train/validation/test split and show leakage risks.

**Misconceptions to catch:** Fitting the scaler on all data (leakage); accuracy on imbalanced data; overfitting a CV score; feature importance ≠ causality.

**Exercises from:** ISLP end-of-chapter exercises and labs; Géron end-of-chapter exercises; Kaggle Playground Series

## 05 · Linux, shell and Git (`05-linux-shell-git/`)

**Sources:** The Linux Command Line (William Shotts), 7th Internet Edition; Pro Git, 2nd edition (Chacon & Straub)

**Lesson groups:** 05.1 Learning the shell · 05.2 Configuration and environment · 05.3 Common tasks and tools · 05.4 Writing shell scripts · 05.5 Git in depth

**How to teach it:** Run every command in a real Bash (Ubuntu container or KodeKloud lab) before teaching it; macOS BSD tools differ (sed -i, date, grep -P).

**Misconceptions to catch:** Pipes pass text, not files; `>` overwrites, `>>` appends; permissions octal math; `rm` has no trash; rebase rewrites history.

**Exercises from:** learnbyexample grep, sed and awk exercises; [Learn Git Branching](https; KodeKloud Linux Basics and Shell Scripts labs

## 06 · Time series forecasting (`06-time-series/`)

**Sources:** Forecasting: Principles and Practice, the Pythonic Way (Hyndman, Athanasopoulos, Nixtla)

**Lesson groups:** 06.1 Understanding the series · 06.2 The forecaster's toolbox · 06.3 Classical models · 06.4 Many series · 06.5 Modern methods

**How to teach it:** Always use time-ordered splits and benchmark models (naive, seasonal naive) first.

**Misconceptions to catch:** Random CV on time series; MAPE with zeros; forecasting without prediction intervals; ignoring hierarchy coherence.

**Exercises from:** FPP end-of-chapter exercises; Nixtla tutorial notebooks

## 07 · Docker and Kubernetes (`07-docker-and-kubernetes/`)

**Sources:** Nigel Poulton — Docker Deep Dive (2025 edition)

**Lesson groups:** 07.1 The big picture · 07.2 Engine, images, containers · 07.3 Containerizing an app · 07.4 Multi-container apps · 07.5 Networking and data · 07.6 Security · 07.7 AI and optional

**How to teach it:** Build and run every Dockerfile before teaching it; explain what happens in layers.

**Misconceptions to catch:** Containers are not VMs; image vs container; data lost without volumes; `latest` tag; running as root; secrets in images.

**Exercises from:** KodeKloud Docker labs and the hands-on examples in every book chapter

## 08 · Data engineering (`08-data-engineering/`)

**Sources:** Practical Data Engineering (Leanpub, 2026); Learning Spark, 2nd edition; DataExpert-io/data-engineer-handbook

**Lesson groups:** 08.1 Ingestion and loading · 08.2 Modeling and dbt · 08.3 Orchestration · 08.4 Reliability · 08.5 Streaming · 08.6 Big data with Spark · 08.7 Pipeline project

**How to teach it:** Every pipeline step runs locally (DuckDB, dbt, Airflow in Compose); show idempotency and reruns.

**Misconceptions to catch:** Non-idempotent loads; SCD types; full vs incremental loads; Spark laziness (transformations vs actions); shuffles and skew.

**Exercises from:** Rebuild Practical DE's chapter project with your own data source; StrataScratch hard SQL and PySpark questions

## 09 · ML system design and MLOps (`09-mlops-and-ml-system-design/`)

**Sources:** Machine Learning Systems (Vijay Janapa Reddi, Harvard); Made With ML (Goku Mohandas); Chip Huyen — Designing Machine Learning Systems

**Lesson groups:** 09.1 Systems thinking · 09.2 Data and features · 09.3 Training and experiment tracking · 09.4 Software and testing · 09.5 Serving · 09.6 Running in production · 09.7 Design practice

**How to teach it:** Each concept is tied to a running Made With ML step or MLSysBook section; design answers follow requirements → data → model → evaluation → serving → monitoring.

**Misconceptions to catch:** Offline metric ≠ business metric; training–serving skew; data vs concept drift; batch vs online serving trade-offs.

**Exercises from:** Made With ML end-to-end project; MLSysBook end-of-chapter questions; One design question per week

## 10 · AWS for data and ML (`10-aws/`)

**Sources:** AWS Workshops; AWS documentation; KodeKloud AWS playground

**Lesson groups:** 10.1 Cloud fundamentals · 10.2 AWS from code · 10.3 Data in the cloud · 10.4 ML in the cloud · 10.5 Model serving · 10.6 Generative AI

**How to teach it:** Budget alarm first; prefer the KodeKloud sandbox; every resource created gets a teardown step.

**Misconceptions to catch:** IAM least privilege; public S3 buckets; region confusion; forgetting to delete endpoints (cost).

**Exercises from:** AWS Workshops and KodeKloud AWS labs; Official sample questions and AWS Skill Builder prep plans for your target certification

## 11 · Deep learning and NLP (`11-deep-learning-and-nlp/`)

**Sources:** Simon Prince — Understanding Deep Learning (2023); Géron — Hands-On ML, ch. 10–19; Hugging Face LLM Course

**Lesson groups:** 11.1 What a neural network is · 11.2 How learning works · 11.3 Generalizing well · 11.4 Vision (short) · 11.5 Sequences and text · 11.6 Transformers · 11.7 Optional: generative models

**How to teach it:** Derive one forward and backward pass by hand on tiny numbers before using autograd; run every PyTorch cell.

**Misconceptions to catch:** Forgetting `zero_grad`; train vs eval mode (dropout/BatchNorm); tensor shapes; learning rate too high; data leakage in validation.

**Exercises from:** UDL notebooks

## 12 · LLM foundations (`12-llm-foundations/`)

**How to teach it:** Follow Raschka chapter order with the repo code; check tensor shapes at every step.

**Misconceptions to catch:** Causal mask direction; why scale by √d_k; KV cache; pretraining vs fine-tuning; LoRA rank meaning.

**Exercises from:** Raschka's end-of-chapter exercises

## 13 · LLM applications: prompting, RAG, agents, evals (`13-llm-applications/`)

**Sources:** Anthropic — Prompt Engineering Interactive Tutorial; claude-cookbooks; Anthropic Academy; anthropics/courses (archived Aug 2026, read-only); Maxime Labonne — llm-course (LLM Engineer part)

**Lesson groups:** 13.1 Prompt engineering · 13.2 Claude API · 13.3 Recipes · 13.4 RAG and vector search · 13.5 Agents · 13.6 Production

**How to teach it:** Every prompt and API call is run against the real API and the output shown; costs are estimated before running.

**Misconceptions to catch:** RAG chunking and retrieval quality vs the model; evaluating by eyeballing; agents where a workflow is enough; prompt injection through retrieved text.

**Exercises from:** Exercises in Anthropic's prompt tutorial and the notebook assignments in anthropics/courses (archived) and claude-cookbooks

## 14 · LLMOps: evaluation, monitoring, cost (`14-llmops/`)

**Sources:** Chip Huyen — AI Engineering (O'Reilly, 2025); Iusztin & Labonne — LLM Engineer's Handbook (optional)

**Lesson groups:** 14.1 Foundation models · 14.2 Evaluation · 14.3 Prompts and context · 14.4 Fine-tuning and data · 14.5 Inference · 14.6 Production architecture

**How to teach it:** Every claim about quality, latency or cost is backed by a measurement or an eval run.

**Misconceptions to catch:** Judging with an LLM judge without validating it; no regression evals; token cost blind spots; logging sensitive data.

**Exercises from:** Chapter summaries and notes in aie-book; the prompt evaluation course in anthropics/courses (archived) and claude-cookbooks

## 15 · Claude and Claude Code (`15-claude-code/`)

**How to teach it:** Teach each Claude Code feature by trying it in `claude-code-lab/`; check behaviour against the current official docs.

**Misconceptions to catch:** Overloaded CLAUDE.md; broad permissions; hooks that silently fail; context bloat.

**Exercises from:** [learn-claude-code](https; Catalogue

## 16 · Portfolio projects (`16-portfolio-projects/`)

**How to teach it:** Projects follow the brief in `references/projects.md`; you mentor and review, never write the project.

**Misconceptions to catch:** Notebook-only projects; no tests; unclear README; private data.

