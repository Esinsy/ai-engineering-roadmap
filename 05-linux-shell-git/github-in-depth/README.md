# GitHub in depth (theory + practice)

Stage 0 lessons 0.10 and 0.11 taught the basics: commit, push, publish. This module teaches how professionals use GitHub: remotes and sign-in, READMEs, branches and pull requests, code review, conflicts, fixing mistakes, planning with Issues and Projects, CI with GitHub Actions, releases and a strong profile.

**When:** after Stage 0 and KodeKloud *GIT for Beginners* (Stage 1 side lane). G.1–G.7 and G.9 run alongside Python; **G.8 waits until Practical Python ch. 8 (testing)**.

**How:** `teach G.1` … in Claude Code. Each lesson = theory (Feynman) → practice on your own repo → a GitHub Skills exercise → check → `done`.

**Sources (free):** [Pro Git 2e](https://git-scm.com/book/en/v2) (CC BY-NC-SA 3.0) · [GitHub Skills](https://github.com/skills) (interactive exercises, run inside GitHub) · [GitHub Docs](https://docs.github.com)

| # | Lesson | Prerequisites |
|---|---|---|
| G.1 | [How Git talks to GitHub: remotes and sign-in](01-remotes-and-authentication/) | Git 0.10 + GitHub 0.11 + KodeKloud GIT for Beginners |
| G.2 | [Markdown and a README that sells the work](02-markdown-and-readme/) | G.1 |
| G.3 | [Branches and pull requests on your own repo](03-branches-and-pull-requests/) | G.2 |
| G.4 | [Reviewing pull requests](04-reviewing-pull-requests/) | G.3 |
| G.5 | [Merge conflicts without fear](05-merge-conflicts/) | G.3 |
| G.6 | [Fixing mistakes: amend, revert, reset — and leaked secrets](06-fixing-history-and-secrets/) | G.5 |
| G.7 | [Plan in public: Issues, labels, milestones, Projects](07-issues-and-projects/) | G.3 |
| G.8 | [GitHub Actions: tests and checks on every push](08-github-actions-ci/) | G.3 + Practical Python ch. 8 (testing with pytest) — do NOT start before that |
| G.9 | [Releases, GitHub Pages and a professional profile](09-releases-pages-and-profile/) | G.3 (Pages part: G.2) |

## Rules

- GitHub Skills creates a copy of each exercise in your account. Make it **private** and delete it when the exercise is finished, so your profile only shows your own work.
- Never paste tokens or passwords into files, chats or commits. Sign in through VS Code, `gh auth login` or SSH.
