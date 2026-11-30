# G.8 GitHub Actions: tests and checks on every push

Start in Claude Code with `teach G.8`. Claude teaches the theory first (Feynman: simple analogy → how it works → real-world use), then the hands-on part, one step at a time, and waits for you (feynman-teacher skill). At the end it writes the Turkish cheat sheet `lesson.tr.md` here (local only) and the TR+EN summary in `notes.md`.

Status: Not started

**Prerequisites:** G.3 + Practical Python ch. 8 (testing with pytest) — do NOT start before that
**Sources:** GitHub Skills `skills/hello-github-actions`, `skills/test-with-actions` · GitHub Docs: Building and testing Python

## Steps

- [ ] Theory: workflow, event, job, step, runner; YAML basics; free minutes
- [ ] Practice: GitHub Skills `hello-github-actions` then `test-with-actions` (private, delete after)
- [ ] Practice: add `.github/workflows/ci.yml` to your repo: ruff lint + pytest on push and PR; add the status badge to the README
- [ ] Check: break a test on purpose, watch CI fail, fix it in a PR
- [ ] Later, after Docker (topic 07): `skills/publish-docker-images`; after MLOps (topic 09): `skills/reusable-workflows`, `skills/workflow-artifacts`

## Where things go

- Notes and summaries: `notes.md` in this folder (Claude writes them, TR + EN)
- Hands-on changes: your real repo `ai-engineering-roadmap` on a branch named `lesson/G.8-<topic>`
- GitHub Skills exercise repos: create as **private**, delete after finishing — they are templates, not portfolio work
