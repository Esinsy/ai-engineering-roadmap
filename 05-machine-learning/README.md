# 05 · Classical machine learning

Theory from ISLP, practice from Géron; this topic stops at classical ML, neural networks go deeper in 11.

Status: Not started · Prerequisites: 04 Statistics

## Sources

- [An Introduction to Statistical Learning with Python (ISLP, 2023)](https://www.statlearning.com/) — free PDF, Python labs
- [Géron — Hands-On Machine Learning with Scikit-Learn and PyTorch (2025)](https://github.com/ageron/handson-mlp) — paid book; code on GitHub

Book PDFs go in `_books/` inside this folder. It is git-ignored: books are never published, only linked.

## Environment

Géron chapter folders are in `hands-on-ml/`. The lesson groups below pair each ISLP chapter with the matching Géron chapter.

## Lesson groups

Start a group in Claude Code with `teach 05.<group number>` (e.g. `teach 05.1`). One lesson = one chapter or module of the source.

| # | Folder | Chapters | You learn |
|---|---|---|---|
| 05.1 | [`01-fundamentals/`](01-fundamentals/) | ISLP 2 Statistical Learning · Géron 1 ML Landscape, 2 End-to-End Project | Bias–variance, the ML workflow |
| 05.2 | [`02-regression-and-regularization/`](02-regression-and-regularization/) | ISLP 3 Linear Regression, 6 Model Selection and Regularization · Géron 4 Training Models | Linear models, ridge, lasso |
| 05.3 | [`03-classification/`](03-classification/) | ISLP 4 Classification · Géron 3 Classification | Logistic regression, metrics, thresholds |
| 05.4 | [`04-validation/`](04-validation/) | ISLP 5 Resampling Methods · Géron 2 (cross-validation) | Cross-validation, bootstrap |
| 05.5 | [`05-nonlinear-models/`](05-nonlinear-models/) | ISLP 7 Moving Beyond Linearity, 9 Support Vector Machines · Géron appendix C | Splines, GAMs, SVMs |
| 05.6 | [`06-trees-and-ensembles/`](06-trees-and-ensembles/) | ISLP 8 Tree-Based Methods · Géron 5 Decision Trees, 6 Ensembles | Random forests, gradient boosting |
| 05.7 | [`07-unsupervised-learning/`](07-unsupervised-learning/) | ISLP 12 Unsupervised Learning · Géron 7 Dimensionality Reduction, 8 Unsupervised | PCA, clustering |
| 05.8 | [`08-intro-to-neural-networks/`](08-intro-to-neural-networks/) | ISLP 10 Deep Learning · Géron 9 Introduction to ANNs | Bridge to topic 11 |
| 05.9 | [`09-optional-survival-and-multiple-testing/`](09-optional-survival-and-multiple-testing/) | ISLP 11 Survival Analysis, 13 Multiple Testing | Censored data, false discovery rate |

## Also in this folder

- [`readings.md`](readings.md): papers, blogs, newsletters by subtopic
- [`practice.md`](practice.md): exercises and interview prep
- [`projects.md`](projects.md): projects with prerequisites, plus Kaggle ideas
