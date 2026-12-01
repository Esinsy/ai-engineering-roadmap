# The 16-week sprint, books, repos, purchases, pauses

The sprint table lives in `progress.md` ("16-week sprint"). This file says how to run it. ~20–25 hours a week. ML before data engineering. Week 1 starts Monday 2026-11-30; every `/pause` shifts the later weeks by the paused days.

## Choosing what comes next (`/teach next`, `/plan`)

1. If paused → say so; nothing new until `/resume`.
2. Due recalls and katas first (≤ 10 min).
3. The first not-done, not-skipped item of the **current sprint week** in `progress.md`.
4. If the week's items are done early → the next week's first item, or a speed set (`/practice`) if my medium times are over target.
5. If a week runs over → say how many days behind, and offer one cut from the park list or the week's "optional" items. I decide.

## Repo-first sources

Free, current GitHub repos are cloned into the topic's `_books/` (git-ignored) and read with `tools/read_chapter.py`. For each repo:
1. **You study it first:** structure, what each notebook/section teaches, which exercises fit which lesson (write this map into the topic `README.md` the first time).
2. **Teach the idea with Feynman**, coding-first.
3. **Then its questions:** you demonstrate the solving steps (`solving.md`), I code. Never open `Solutions` / `*with_solutions*` files unless I made a real attempt and asked.

| Repo (in `_books/`) | Used in | books.json key |
|---|---|---|
| dabeaz/practical-python | Weeks 1–2, 7 | `practical-python` |
| jakevdp/PythonDataScienceHandbook | Weeks 2–3 | `pdsh` |
| guipsamora/pandas_exercises | Weeks 2–3 (pandas speed) | `pandas-ex` |
| rougier/numpy-100 | Week 3 (first 40) | `numpy100` |
| AllenDowney/ThinkStats (3e) | Week 4 | `thinkstats` |
| ageron/handson-mlp (notebooks of Géron's book) | Weeks 5–7 | `handson-mlp` |
| GokuMohandas/Made-With-ML | Week 8 (link only; clone when the week starts) | — |
| DataTalksClub data-engineering-zoomcamp, DataExpert-io data-engineer-handbook | Weeks 9–11 (clone when the week starts) | — |
| anthropics/claude-cookbooks, mlabonne/llm-course, NirDiamant/RAG_Techniques | Weeks 11–14 (clone when the week starts) | — |
| Interview banks: alexeygrigorev/data-science-interviews, alirezadir/AIMLInterviews, OBenner/data-engineering-interview-questions, chiphuyen/ml-interviews-book | Concept questions on finished topics | — |

Archived or dead sources: `anthropics/courses` is archived (Aug 2026, read-only) — use `claude-cookbooks` and Anthropic Academy first. `SimranAnand1/LLMInterviewQuestions` is nearly empty — use alirezadir/AIMLInterviews (GenAI section).

## Purchases (remind me one week before)

At `/plan` and at `/done`, if a purchase week is within 7 days, say it in one line with the reason, and check the current price/edition with a web search before reminding.

| Book | Buy by | Why then | Format note |
|---|---|---|---|
| Géron, *Hands-On Machine Learning with Scikit-Learn and PyTorch* (O'Reilly, 2025) | start of week 5 (remind week 4) | ML weeks 5–7 | The e-book is DRM'd (Adobe), so it can't go into `_books`; I read it in its reader and you teach from the `handson-mlp` notebooks + my page notes. An O'Reilly subscription is an alternative. |
| *Practical Data Engineering* (Leanpub) | start of week 9 (remind week 8) | DE weeks 9–11 | DRM-free PDF → `08-data-engineering/_books/`, add to `tools/books.json` with its outline. |

Nothing else needs buying in the sprint. Video platforms are not needed.

## Book mastery rules

A **chapter is done** only when all four are true:
1. I wrote the chapter's key code **from scratch** (level 2), not copied.
2. I solved the chapter's end-of-chapter exercises (or the repo's matching exercises).
3. I answered one interview question on it (concept or coding).
4. The chapter's main snippet is in the kata list if it is a common one.

A **book is done** after a mastery check: 5 mixed questions across chapters + one small build from scratch (e.g. for Géron ch. 2–4: an end-to-end pipeline on a new dataset in ≤ 60 min). Track per-book % in `progress.md` ("Book mastery").

## Interview pauses (`/pause`, `/resume`)

`/pause interview <company/role>`:
1. Write `Paused: <date> — interview <company/role>` at the top of the sprint table in `progress.md`.
2. Ask me for the job post link or text (or read it if I gave it). List the 5–8 skills it asks for, mapped to what I've done (`progress.md`, learner model): strong / review / gap.
3. Build a short prep plan in `interview-practice/mock/<date>-<company>.md`: review items (from my own notes), 5–10 practice questions on the "review" items, 3–5 concept questions, 2–3 behavioral STAR prompts, one "tell me about a project" pitch based on my portfolio. Gaps get a 1-page crash note, not a new course.
4. Run it with `/practice` and `/mock` until I say the interview is done.

`/resume`:
1. Remove the `Paused` line; add `Paused <from>–<to> (<company>)` to the log under the sprint table; shift the remaining weeks' dates.
2. Ask (optional) how the interview went; any question I couldn't answer becomes a recall item or a lesson note.
3. Start with all overdue recalls and katas, then the lesson where I left off.
