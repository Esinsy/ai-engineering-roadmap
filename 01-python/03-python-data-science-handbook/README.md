# Python Data Science Handbook (Jake VanderPlas)

Python Data Science Handbook by Jake VanderPlas — https://github.com/jakevdp/PythonDataScienceHandbook (text CC BY-NC-ND 3.0, code MIT). The book's text is not copied here: read it in `_reference-repo/` or online; your teacher explains it in their own words and writes original exercises.

NumPy, pandas, Matplotlib/Seaborn and scikit-learn, written for people who already know Python. Take it after Practical Python sections 1–2 at the latest.

Status: Not started

## How this folder works

- `_reference-repo/`: clone of the book's notebooks and data (ignored by git). Recreate with
  `git clone --depth 1 https://github.com/jakevdp/PythonDataScienceHandbook.git _reference-repo`.
- `NN-chapter/NN-section/practice.py`: one `# %%` file per section. `teach 3.8` → Claude explains the section in depth, then writes original exercises with `assert` checks here. Use the book's datasets from `_reference-repo/notebooks/data/` or your own data from `data/`.
- `notes.md`: 3 bullets in your own words, and where you got stuck.

## Chapters (in order)

- [ ] `01-jupyter-and-ipython/` — 1. Jupyter and IPython (7 sections) — optional — Jupyter tooling; 1.6 Errors and Debugging and 1.7 Profiling and Timing are the most useful
- [ ] `02-numpy/` — 2. NumPy (9 sections)
- [ ] `03-pandas/` — 3. Pandas (12 sections)
- [ ] `04-matplotlib-and-seaborn/` — 4. Matplotlib and Seaborn (13 sections)
- [ ] `05-machine-learning-with-scikit-learn/` — 5. Machine Learning with Scikit-Learn (14 sections) — optional — Géron (Stage 3) covers ML in more depth; use as a second view
