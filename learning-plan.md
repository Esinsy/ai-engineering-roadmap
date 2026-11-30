# Learning plan: Python → ML → LLMs → Claude and Claude Code

Goal: for the invent.ai Data Scientist–PM role, strengthen Python, learn ML hands-on, understand LLMs from the inside, and use Claude and Claude Code in depth.

The plan is split by topic, not by week. The order is a suggestion; tracking lives in `progress.md`. Each source's lesson list is in its folder's `README.md`, in the source's current order.

## Folder tree

```
ai-engineering-roadmap/
├── 00-vscode-and-tools/       Stage 0 · 14 hands-on lessons: window, files, tabs, editing, navigation, settings, terminal, running Python, Python extension, Git, GitHub, Copilot, Claude Code, course workflow
├── 01-python/
│   ├── 01-practical-python/    Beazley · 9 sections · 41 lessons · ~130 exercises (main Python course)
│   ├── 02-python-mastery/      Beazley · 9 sections · 51 exercises (advanced)
│   └── 03-python-data-science-handbook/   VanderPlas · NumPy · pandas · Matplotlib/Seaborn · (Jupyter, scikit-learn optional)
├── 02-kodekloud/                           all KodeKloud courses, in study order
│   ├── 01-linux-basics/                        10 modules
│   ├── 02-shell-scripts-for-beginners/         6 modules
│   ├── 03-git-for-beginners/                   7 modules
│   ├── 04-claude-code-for-beginners/           6 modules
│   ├── 05-docker-for-the-absolute-beginner/    11 modules
│   ├── 06-prompt-engineering-101/              6 modules
│   ├── 07-loop-engineering/                    4 modules
│   ├── 08-mcp-for-beginners/                   4 modules
│   ├── 09-ai-agents-fundamentals/              3 modules
│   └── 10-kubernetes-for-the-absolute-beginners/   11 modules (optional)
├── 03-machine-learning/hands-on-ml/        Géron: prerequisites + 19 chapters + Appendices A–F
├── 04-llm/
│   ├── 01-foundations/         Karpathy
│   └── 02-llms-from-scratch/   Raschka: setup · Appendix A · Chapters 1–7 (+ bonus folders) · Appendices B–E
├── 05-claude/
│   ├── anthropic-academy/      Claude 101 · Claude Code 101 · Agent Skills · Subagents · Claude Code in Action · Claude API · MCP
│   └── claude-code-lab/        CLAUDE.md · permissions · skills · subagents · hooks · MCP · plugins · headless
├── 06-projects/                EDA project · portfolio project with evals
├── data/  notes/
└── progress.md · learning-plan.md · study-guide.md · CLAUDE.md
```

In the Beazley Python courses each lesson folder has `practice.py` (tasks and tests your teacher writes, your solutions) and `notes.md`; the programs the course builds live in `Work/` / `work/`. Elsewhere, each lesson/chapter folder has `lesson.py` (code along with the source), `exercise.py` (exercises + your own data) and `notes.md`. KodeKloud modules have `practice.md` (terminal commands) instead of `.py` files. The `.py` files are split into `# %%` cells and run cell by cell in VS Code's Interactive Window (see `study-guide.md`). Chapter `README.md` files list the sections.

## Stages

| Stage | Main lane | Side lane (Claude/tools) | Outcome |
|---|---|---|---|
| 0. VS Code and tools | `00-vscode-and-tools/`, taught hands-on by Claude Code | — | Comfortable in VS Code, terminal and Claude Code |
| 1. Python fundamentals | Practical Python (Beazley), taught by Claude Code | Claude 101, Linux Basics, Shell Scripts, Git | Comfortable Python, terminal and git |
| 2. Python for data | Python Data Science Handbook: NumPy, pandas, Matplotlib (taught by Claude Code) | Claude Code 101, KodeKloud CC for Beginners (1–4), lab 01–02, KodeKloud Docker | EDA project on GitHub, in a container |
| 3. Classical ML | Géron Chapters 1–9 (+ prerequisites, Appendix C) | Agent Skills, Subagents, lab 03–04 | Your own skill and subagent |
| 4. Deep learning | Géron Chapters 10–13 (+ Appendix A) | Karpathy, prompt engineering, KodeKloud CC (5–6), Loop Engineering, lab 05, Claude Code in Action | Comfortable with PyTorch |
| 5. LLM from scratch | Raschka: setup, Appendix A, Chapters 1–7, Appendices D, E, B | Academy Claude API, Academy MCP, KodeKloud MCP, lab 06 | Your own GPT; first tool with the Claude API |
| 6. Advanced DL + agents | Géron Chapters 14–19 (+ Appendices B, D, E, F) | AI Agents Fundamentals, lab 07–08, Kubernetes (optional) | Portfolio project with evals |
| 7. Advanced Python | Advanced Python Mastery (Beazley) | — | Deep understanding of the language |

## Why this order

- **Python first, by doing:** the books and the Claude API code assume Python. Beazley's Practical Python is ~130 exercises built around real data files (portfolios, prices), so you write code from the first hour instead of watching videos; Claude Code teaches each lesson in depth before the exercises.
- **Advanced Python Mastery later:** metaprogramming, descriptors and coroutines are not prerequisites for ML/LLMs, so it can start any time after Stage 2.
- **Géron 1–13 before Raschka:** Raschka assumes PyTorch and neural networks. Géron Chapter 10 teaches PyTorch, so Raschka's Appendix A becomes a review.
- **Géron 14–17 after Raschka:** writing a transformer from scratch first (Raschka) and then using it with Hugging Face (Géron 14–15) sticks better.
- **KodeKloud in one folder:** all KodeKloud courses sit in `02-kodekloud/`, numbered in the order you take them across stages. Only the beginner course of each DevOps topic is included; the full Linux, Docker and Kubernetes paths are built for DevOps roles.
- **Docker at the end of Stage 2, Kubernetes optional in Stage 6:** Docker is how ML models and LLM apps get packaged, so you use it right away on the EDA project. For Kubernetes, knowing the concepts (pod, deployment, service) is enough for this role.
- **Claude Code from day one:** in each stage you learn one feature and use it in that stage's work, so Claude Code becomes your working tool rather than a separate course.

## Sources

| Source | Link |
|---|---|
| Practical Python Programming (Beazley) | https://github.com/dabeaz-course/practical-python |
| Advanced Python Mastery (Beazley) | https://github.com/dabeaz-course/python-mastery |
| Python Data Science Handbook (VanderPlas) | https://github.com/jakevdp/PythonDataScienceHandbook |
| KodeKloud | https://learn.kodekloud.com |
| Géron, Hands-On Machine Learning with Scikit-Learn and PyTorch | https://github.com/ageron/handson-mlp |
| Raschka, Build a Large Language Model (From Scratch) | https://github.com/rasbt/LLMs-from-scratch |
| Anthropic Academy | https://anthropic.skilljar.com |
| Claude Code docs | https://code.claude.com/docs |
