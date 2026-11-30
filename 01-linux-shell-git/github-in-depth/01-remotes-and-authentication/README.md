# G.1 How Git talks to GitHub: remotes and sign-in

Start in Claude Code with `teach G.1`. Claude teaches the theory first (Feynman: simple analogy → how it works → real-world use), then the hands-on part, one step at a time, and waits for you (feynman-teacher skill). At the end it writes the Turkish cheat sheet `lesson.tr.md` here (local only) and the TR+EN summary in `notes.md`.

Status: Not started

**Prerequisites:** Git 0.10 + GitHub 0.11 + KodeKloud GIT for Beginners
**Sources:** Pro Git 2e §2.5 Working with Remotes, §6.1 Account Setup · GitHub Skills `skills/introduction-to-git`

## Steps

- [ ] Theory: local repo vs remote; `origin`, tracking branch, `fetch` vs `pull` vs `push` (analogy: your notebook and the library copy)
- [ ] Theory: why GitHub refused your password (Nov 2026 error) — HTTPS + credential manager/token, SSH keys, `gh auth login`, two-factor
- [ ] Practice: `git remote -v`, `git branch -vv`, `git fetch` + `git status` on `ai-engineering-roadmap`
- [ ] Practice: after the repo rename, point the remote to the new name with `git remote set-url origin …` and push
- [ ] Practice: clone the repo into a temp folder, change a line on github.com, then `git pull` the change
- [ ] Check: explain in 3 sentences what happens on `git push` (Claude writes the TR+EN summary)

## Where things go

- Notes and summaries: `notes.md` in this folder (Claude writes them, TR + EN)
- Hands-on changes: your real repo `ai-engineering-roadmap` on a branch named `lesson/G.1-<topic>`
- GitHub Skills exercise repos: create as **private**, delete after finishing — they are templates, not portfolio work
