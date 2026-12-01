# 06 · Time series forecasting

Forecast with classical, ML and modern models; evaluate honestly; turn forecasts into decisions.

Status: Not started · Prerequisites: 04 Machine learning

## Sources

- [Forecasting: Principles and Practice, the Pythonic Way (Hyndman, Athanasopoulos, Nixtla)](https://otexts.com/fpppy/) — free online; statsforecast, mlforecast, neuralforecast

Book PDFs go in `_books/` inside this folder. It is git-ignored: books are never published, only linked.

## Environment

Nixtla libraries in the project `.venv` (added to requirements.txt when the topic starts).

## Lesson groups

Start a group in Claude Code with `teach 06.<group number>` (e.g. `teach 06.1`). One lesson = one chapter or module of the source.

| # | Folder | Chapters | You learn |
|---|---|---|---|
| 06.1 | [`01-understanding-the-series/`](01-understanding-the-series/) | FPP: Getting Started → Time Series Graphics → Decomposition → Features | Trend, seasonality, decomposition |
| 06.2 | [`02-forecasters-toolbox/`](02-forecasters-toolbox/) | FPP: The Forecaster's Toolbox | Benchmarks, error metrics, time-series cross-validation |
| 06.3 | [`03-classical-models/`](03-classical-models/) | FPP: Regression → Exponential Smoothing → ARIMA → Dynamic Regression | ETS, ARIMA, exogenous variables (price, holidays) |
| 06.4 | [`04-many-series/`](04-many-series/) | FPP: Hierarchical and Grouped Time Series | Coherent store × product × region forecasts |
| 06.5 | [`05-modern-methods/`](05-modern-methods/) | FPP: Neural Networks → Foundation Models | NHITS-style networks, pretrained forecasting models |

## Also in this folder

- [`readings.md`](readings.md): papers, blogs, newsletters by subtopic
- [`practice.md`](practice.md): exercises and interview prep
- [`projects.md`](projects.md): projects with prerequisites, plus Kaggle ideas
