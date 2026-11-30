# 11 · Deep learning and NLP

The foundations LLMs need: backpropagation, losses, optimization, regularization, embeddings, sequences, attention.

Status: Not started · Prerequisites: 05 Machine learning

## Sources

- [Simon Prince — Understanding Deep Learning (2023)](https://udlbook.github.io/udlbook/) — free PDF, PyTorch notebooks
- [Géron — Hands-On ML, ch. 10–19](https://github.com/ageron/handson-mlp) — chapter folders in `hands-on-ml/`
- [Hugging Face LLM Course](https://huggingface.co/learn/llm-course) — free, written chapters and notebooks

Book PDFs go in `_books/` inside this folder. It is git-ignored: books are never published, only linked.

## Environment

PyTorch in the project `.venv`; Colab for GPU-heavy notebooks.

## Lesson groups

Start a group in Claude Code with `teach 11.<group number>` (e.g. `teach 11.1`). One lesson = one chapter or module of the source.

| # | Folder | Chapters | You learn |
|---|---|---|---|
| 11.1 | [`01-what-is-a-neural-network/`](01-what-is-a-neural-network/) | UDL 2 Supervised → 3 Shallow → 4 Deep Networks · Géron 10 | Layers, activations, PyTorch tensors |
| 11.2 | [`02-how-learning-works/`](02-how-learning-works/) | UDL 5 Loss Functions → 6 Fitting Models → 7 Gradients and Initialization · Géron appendix A | Loss, SGD and Adam, backpropagation |
| 11.3 | [`03-generalization/`](03-generalization/) | UDL 8 Measuring Performance → 9 Regularization · Géron 11 | Overfitting, dropout, normalization |
| 11.4 | [`04-vision-short/`](04-vision-short/) | UDL 10 Convolutional → 11 Residual Networks · Géron 12 | CNNs and residual connections |
| 11.5 | [`05-sequences-and-text/`](05-sequences-and-text/) | Géron 13–14 · HF LLM Course 1–2 | Tokenization, embeddings, RNNs, towards attention |
| 11.6 | [`06-transformers/`](06-transformers/) | UDL 12 Transformers · Géron 15 · HF LLM Course 3–7 | Architecture, fine-tuning, tokenizers, classic NLP tasks |
| 11.7 | [`07-optional-generative/`](07-optional-generative/) | UDL 14–18 · Géron 16–19 | Multimodal, diffusion, RL |

## Also in this folder

- [`readings.md`](readings.md): papers, blogs, newsletters by subtopic
- [`practice.md`](practice.md): exercises and interview prep
- [`projects.md`](projects.md): projects with prerequisites, plus Kaggle ideas
