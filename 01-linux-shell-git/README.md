# 01 · Linux, shell and Git

Work confidently in a Linux terminal, automate data tasks with Bash, and use Git like a professional.

Status: Not started · Prerequisites: Stage 0 (VS Code and tools)

## Sources

- [The Linux Command Line (William Shotts), 7th Internet Edition](https://www.linuxcommand.org/tlcl.php) — free PDF, Creative Commons
- [Pro Git, 2nd edition (Chacon & Straub)](https://git-scm.com/book/en/v2) — free online and PDF, CC BY-NC-SA

Book PDFs go in `_books/` inside this folder. It is git-ignored: books are never published, only linked.

## Environment

The book assumes Linux and Bash; the Mac terminal is zsh with BSD tools. Practise in an Ubuntu Docker container in the VS Code terminal or in the KodeKloud Linux lab. Claude Code tells you which one to use in each lesson.

## Lesson groups

Start a group in Claude Code with `teach 01.<group number>` (e.g. `teach 01.1`). One lesson = one chapter or module of the source.

| # | Folder | Chapters | You learn |
|---|---|---|---|
| 01.1 | [`01-learning-the-shell/`](01-learning-the-shell/) | TLCL: What Is the Shell → Navigation → Exploring the System → Manipulating Files → Working with Commands → Redirection → Expansion → Keyboard Tricks → Permissions → Processes | File system, pipes, redirection, permissions, processes |
| 01.2 | [`02-configuration-and-environment/`](02-configuration-and-environment/) | TLCL: The Environment → A Gentle Introduction to vi(m) → Customizing the Prompt | Environment variables, PATH, .bashrc, a terminal editor |
| 01.3 | [`03-common-tasks-and-tools/`](03-common-tasks-and-tools/) | TLCL: Package Management → Networking → Searching for Files → Archiving and Backup → Regular Expressions → Text Processing | Installing packages, ssh, find, tar, regex, grep/sed/awk/sort/cut on CSV files |
| 01.4 | [`04-writing-shell-scripts/`](04-writing-shell-scripts/) | TLCL: Writing Your First Script → Starting a Project → Top-Down Design → if → Reading Keyboard Input → while/until → Troubleshooting → case → Positional Parameters → for → Strings and Numbers → Arrays | Scripts that automate data work |
| 01.5 | [`05-pro-git/`](05-pro-git/) | Pro Git: Getting Started → Git Basics → Git Branching → GitHub → (optional) Git Internals | Branching, merging, rebasing, pull requests, how Git stores data |

KodeKloud labs (`kodekloud-linux-basics/`, `kodekloud-shell-scripts/`, `kodekloud-git/`) are extra practice at the end of each group. `github-in-depth/` (G.1–G.9) follows group 05.

## Also in this folder

- [`readings.md`](readings.md): papers, blogs, newsletters by subtopic
- [`practice.md`](practice.md): exercises and interview prep
- [`projects.md`](projects.md): projects with prerequisites, plus Kaggle ideas
