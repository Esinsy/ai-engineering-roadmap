# G.6 Fixing mistakes: amend, revert, reset — and leaked secrets

Start in Claude Code with `teach G.6`. Claude teaches the theory first (Feynman: simple analogy → how it works → real-world use), then the hands-on part, one step at a time, and waits for you (feynman-teacher skill). At the end it writes the Turkish cheat sheet `lesson.tr.md` here (local only) and the TR+EN summary in `notes.md`.

Status: Not started

**Prerequisites:** G.5
**Sources:** Pro Git 2e §2.4 Undoing Things, §7.6 Rewriting History, §7.7 Reset Demystified · GitHub Skills `skills/change-commit-history`, `skills/introduction-to-secret-scanning`

## Steps

- [ ] Theory: safe (revert) vs history-rewriting (amend, reset, rebase) commands; never rewrite pushed shared history
- [ ] Theory: what to do if a token or password is pushed: revoke first, then clean history; push protection
- [ ] Practice: GitHub Skills `change-commit-history` (private, delete after)
- [ ] Practice: turn on secret scanning + push protection for `ai-engineering-roadmap`
- [ ] Check: interview question "You pushed an API key — what do you do?" (Claude writes STAR TR+EN)

## Where things go

- Notes and summaries: `notes.md` in this folder (Claude writes them, TR + EN)
- Hands-on changes: your real repo `ai-engineering-roadmap` on a branch named `lesson/G.6-<topic>`
- GitHub Skills exercise repos: create as **private**, delete after finishing — they are templates, not portfolio work
