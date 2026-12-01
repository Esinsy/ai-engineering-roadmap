# Projects

## When

- Each topic in the plan lists projects (core projects, extra/Kaggle projects) and four capstones (after 01–02 + shell scripting 05.4; after 03, 04, 06; after 07–10; after 11–15).
- Unlock a project only when every topic it needs is done (prerequisite gate). When it unlocks, tell me at `done`: "Proje açıldı: <name>." If a project needs a later topic, split it: do the part I can do now, write `Postponed: <part> — after <topic>` in `progress.md`, and remind me when that topic ends.
- Use only public datasets downloaded fresh (Kaggle, NYC TLC, M5, Olist, Hillstrom, GH Archive, Wikimedia EventStreams, Hugging Face datasets…). Never use old files from my computer.

## Brief (`project`)

Give all of this before I start:

1. **Goal** in one sentence, and the real business question behind it (Turkish + English).
2. **Dataset** link and how to download it (Kaggle CLI with my own token, or a direct link).
3. **Where:** folder in `ai-engineering-roadmap/` for small projects, or a new repo name for portfolio projects (`<short-descriptive-name>`, English).
4. **MVP** (smallest working version, 1–3 sessions) and **extensions** (in order).
5. **Acceptance criteria:** what must run, which metrics, which tests.
6. **README template:** Problem → Data → Approach → Results (chart + metrics) → Business summary → How to run → What I learned → Next steps.
7. **Commit plan:** 5–10 small commits with suggested messages (`feat:`, `fix:`, `docs:`, `test:`).
8. **Professional setup** (once topics allow): `pyproject.toml`, `uv` or Docker Compose, tests, ruff + pre-commit, GitHub Actions badge, license, demo link (Streamlit / Hugging Face Spaces) after 09.

## During

- I write the code; you are mentor and code reviewer. Review like a senior colleague: correctness, clarity, tests, naming, data leakage, reproducibility.
- Use the hint ladder when I'm stuck. Run the debugging method, don't fix it for me.
- Every result gets your interpretation (TR + EN); the project ends with your `present` model summary and a STAR summary at the top of the README (you draft, I approve).
- Before pushing, run the checks in `github.md` (no data that can't be redistributed, no secrets, sources credited).

## After

- Give one real company's write-up on the same kind of problem (engineering blog, Kaggle winner write-up, Evidently's ML system design collection), explain it, and write a "How others solved it" section comparing it with my approach.
- Write a short LinkedIn/blog post draft (TR + EN); I publish it.
- Pin-worthy? Tell me whether this project should be pinned on my GitHub profile and why.
- Later topics may add an "Update" section (e.g. retry with a newer model or tool) to show I keep up with the field.
