# G.3 Branches and pull requests on your own repo

Start in Claude Code with `teach G.3`. Claude teaches the theory first (Feynman: simple analogy → how it works → real-world use), then the hands-on part, one step at a time, and waits for you (feynman-teacher skill). At the end it writes the Turkish cheat sheet `lesson.tr.md` here (local only) and the TR+EN summary in `notes.md`.

Status: Not started

**Prerequisites:** G.2
**Sources:** Pro Git 2e ch. 3 Git Branching, §6.2 Contributing to a Project · GitHub Skills `skills/introduction-to-github`

## Steps

- [ ] Theory: a branch is a sticky note pointing at a commit; HEAD; merge vs fast-forward
- [ ] Theory: what a pull request is and why teams use them even when working alone
- [ ] Practice: GitHub Skills `introduction-to-github` (private repo, delete after)
- [ ] Practice: `git switch -c lesson/G3-readme` → commit → push → open a PR → self-review → merge → delete branch
- [ ] Practice: good commit messages (imperative, ≤72 chars, one change per commit) — rewrite 3 bad examples
- [ ] Check: interview question "Walk me through your Git workflow" — Claude writes the model answer TR+EN

## Where things go

- Notes and summaries: `notes.md` in this folder (Claude writes them, TR + EN)
- Hands-on changes: your real repo `ai-engineering-roadmap` on a branch named `lesson/G.3-<topic>`
- GitHub Skills exercise repos: create as **private**, delete after finishing — they are templates, not portfolio work
