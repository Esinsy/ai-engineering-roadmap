# GitHub: professional and license-safe pushes

Run this check at every `done`, before suggesting a commit, and before every push. If something fails, say what and how to fix it; never push it.

## What goes to GitHub

- My own code: exercise solutions, interview solutions, projects, scripts, tests.
- Notes written in our own words (English): `README.md`, `notes.md`, `reading-notes.md`, STAR blocks, design docs.
- Links to sources, datasets and platform questions — not their content.
- Small, permissively licensed sample data only if its license allows redistribution; otherwise a download script.

## What never goes to GitHub

- Book PDFs, book text or translations of book text (`*.tr.md` stays local; `_books/` and `_reference-repo/` are in `.gitignore`).
- Platform question text (StrataScratch, DataLemur, DataInterview): only the link and a one-line description in our own words. Their solutions and discussions are not copied.
- Kaggle competition data and datasets whose license doesn't allow redistribution: use a `download_data.sh` / `make data` script instead.
- Secrets: `.env`, API keys, tokens, `kaggle.json`.
- Screenshots (`screens/`), large files (> 50 MB), model weights, `.venv/`.

## Credit and licenses

- Each lesson or topic README ends with **Sources**: title, author, link, license.
- Exercises from CC BY-SA courses (Beazley): restate briefly in our own words, credit the course, and keep the files that contain those restatements under the same license (note it in the topic README). Everything else of mine: MIT for code, CC BY 4.0 for notes.
- Book exercises with restrictive licenses (VanderPlas text, Géron, Raschka, paid books): don't restate them; write our own exercises and reference the chapter ("inspired by Géron, ch. 4").
- The repo root has `LICENSE` (MIT) and a short "Content and licenses" section in `README.md` explaining the above.

## Pre-push check (run it, show the result)

```bash
git status --short
git diff --cached --name-only | grep -Ei '\.(pdf|epub|parquet|csv|pt|bin|ckpt)$|\.tr\.md$|\.env$|kaggle\.json|screens/' || echo "OK: no blocked files staged"
git diff --cached | grep -Ei 'api[_-]?key|secret|token|password' || echo "OK: no secrets"
find . -type f -size +50M -not -path './.git/*' -not -path './.venv/*'
```

Then skim the staged diff for copied text (long paragraphs that read like a book or platform question).

## Making it look professional

- Small, meaningful commits (`feat:`, `fix:`, `docs:`, `test:`), one idea per commit.
- Tag at each topic end (`vNN-<topic>`) and a release note listing what was learned and built.
- Every project: README (Problem → Data → Approach → Results → Business summary → How to run → What I learned → Next steps), tests, ruff + pre-commit, CI badge, one-command setup, demo link when available.
- Keep the profile README and pinned repos up to date at each topic end.

## Local pre-commit hook

`.git/hooks/pre-commit` (local, not versioned) blocks PDFs/EPUBs, `_books/`, `*.tr.md`, `screens/`, Parquet/DuckDB/SQLite files, `.env`, keys, Terraform state, files over 5 MB, and anything that looks like an API key or token. If it blocks a commit, explain why and help me unstage (`git restore --staged <file>`); never bypass it with `--no-verify`. If the repo is cloned on a new machine, reinstall the hook from this description.
