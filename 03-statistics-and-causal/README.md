# 03 · Statistics and causal inference

Describe data, estimate with uncertainty, test hypotheses, and measure real effects with and without experiments.

Status: Not started · Prerequisites: 01 Python, 02 SQL

## Sources

- [Think Stats, 3rd edition (Allen Downey, 2025)](https://allendowney.github.io/ThinkStats/) — free, notebooks, CC BY-NC
- [Causal Inference for the Brave and True (Matheus Facure)](https://matheusfacure.github.io/python-causality-handbook/) — free, MIT

Book PDFs go in `_books/` inside this folder. It is git-ignored: books are never published, only linked.

## Environment

Jupyter notebooks from each book, run in VS Code with the project `.venv`.

## Lesson groups

Start a group in Claude Code with `teach 03.<group number>` (e.g. `teach 03.1`). One lesson = one chapter or module of the source.

| # | Folder | Chapters | You learn |
|---|---|---|---|
| 03.1 | [`01-distributions/`](01-distributions/) | Think Stats: Exploratory Data Analysis → Distributions → Probability Mass Functions → Cumulative Distribution Functions → Modeling Distributions → Probability Density Functions | Know your data, choose a distribution |
| 03.2 | [`02-relationships-and-inference/`](02-relationships-and-inference/) | Think Stats: Relationships Between Variables → Estimation → Hypothesis Testing | Correlation, confidence intervals, hypothesis tests by simulation |
| 03.3 | [`03-regression/`](03-regression/) | Think Stats: Least Squares → Multiple Regression | Interpreting regression |
| 03.4 | [`04-intro-to-causality/`](04-intro-to-causality/) | Facure 1–7: Introduction to Causality → Randomised Experiments → Stats Review → Graphical Causal Models → Linear Regression → Grouped and Dummy Regression → Beyond Confounders | A/B tests, confounding, causal graphs |
| 03.5 | [`05-effects-from-observational-data/`](05-effects-from-observational-data/) | Facure 8–16: Instrumental Variables → Non-Compliance and LATE → Matching → Propensity Score → Doubly Robust → Difference-in-Differences → Panel Data → Synthetic Control → Regression Discontinuity | Estimating effects when you cannot run an experiment |
| 03.6 | [`06-heterogeneous-effects/`](06-heterogeneous-effects/) | Facure Part II: heterogeneous effects, meta-learners, debiased/orthogonal ML | “Who does the campaign work for?” |

Think Stats' time series and survival analysis chapters are optional preparation for 06.

## Also in this folder

- [`readings.md`](readings.md): papers, blogs, newsletters by subtopic
- [`practice.md`](practice.md): exercises and interview prep
- [`projects.md`](projects.md): projects with prerequisites, plus Kaggle ideas
