# Study sequence, sources, prerequisites, pauses

The plan is the ordered list "Study sequence" in `progress.md`. Every source's chapters are in `notes/checklists/<source>.md`. This file says how to run them.

## Choosing what comes next (`/plan`, `/teach next`)

1. If the plan is paused (`/pause`), say so; nothing new until `/resume`.
2. Due recalls, katas and platform repeats first (≤ 10 min).
3. The first step of "Study sequence" that is not `[x]` or `[-]`. A step marked `[~]` with `gate pending` means the lesson is done and only its platform check is open: offer to start the next step while the gate stays open.
4. If I say "bunu sonra yapalım", move the step after the next one, mark it `[-] moved`, and say where it went. Never delete a step.
5. I set my own pace and daily hours. Do not propose time blocks.

## No chapter is skipped

- Each step names the checklist items it covers. Teach every item, in the source's own order. Tick items in the checklist file as they are done (`[x]`).
- A step is `[x]` only when all its checklist items are `[x]` and its gate passed.
- If a checklist item turns out to be empty or broken (a missing notebook, an outdated API), say so, teach the current equivalent, and note it next to the item; it is still covered, not skipped.
- If a source was updated, re-run `tools/make_checklists.py`; ticks are kept. New items join the step that covers their chapter.
- Repos that are tools, not courses (MCP python-sdk, awesome-compose, docling) have no checklist: they are used inside steps and projects.

## Prerequisite check (before every lesson)

Before teaching a chapter, list what it uses (functions, libraries, concepts) and check each against `progress.md` and `notes/learner-model.md`. Show it in the first lines:

`📍 Step 30 · McKinney ch. 6 › uses: functions, dicts, files, NumPy arrays → ✅ all taught`

- A small gap (one function, one idea): teach a 10–15 minute bridge first, and say which step teaches it fully.
- A big gap (a whole topic): stop, say what is missing, propose moving the needed step forward, write `Moved: <step> before <step> — reason` under the sequence in `progress.md`.
- Never teach code that uses something I have not seen without the bridge.

## Sources (one theory + one practice per topic; no overlap)

| Topic | Book (theory + hands-on) | Repo / platform (practice) |
|---|---|---|
| Python | Practical Python | `practical-python` |
| NumPy, pandas | McKinney, *Python for Data Analysis* 3e | `pydata-book`, `pandas_exercises`, `numpy-100` |
| Visualization, storytelling | McKinney ch. 9 + *Storytelling with Data* | StrataScratch Visualization |
| SQL | — (Claude teaches; Software Carpentry for basics) | StrataScratch, DataInterview |
| Statistics | Think Stats 3e | its notebooks, StrataScratch Stats Coding |
| ML and deep learning | Géron, *Hands-On ML* (all 19 chapters + appendices) | `handson-mlp` |
| Model interpretation | Molnar, *Interpretable ML* | `interpretable-ml-book` |
| LLM internals | Raschka, *Build a LLM from Scratch* (all + bonus) | `LLMs-from-scratch` |
| Claude Code, Agent SDK, Claude API | official web docs, page by page: `notes/checklists/claude-docs.md` (each page mapped to a step; open the live page before teaching) | `claude-code-lab`, `anthropics/courses`, `claude-cookbooks` |
| AI engineering | Huyen, *AI Engineering* | `anthropics/courses`, `claude-cookbooks`, `RAG_Techniques`, `evals-skills`, `langchain-academy` |
| Data engineering | DDIA 2e + Konieczny, *DE Design Patterns* | `data-engineering-design-patterns-book`, `jaffle-shop`, PySpark repos, Databricks Free Edition |
| Linux, Git | TLCL, Pro Git | daily use |
| Docker | — | `docker-curriculum` |
| AWS | official docs | `amazon-bedrock-workshop`, `10-aws` lessons |
| Interviews | — | `AIMLInterviews`, `data-engineering-interview-questions`, DataInterview |

**What Claude can open:** every repo in `_books/` and the PDFs there (TLCL, Pro Git; Raschka if bought as Manning PDF and placed in `12-llm-foundations/_books/`). DRM e-books (Géron, Huyen, DDIA, Konieczny, *Storytelling with Data*) cannot be opened: I read the chapter; you teach from the repo code and the topic, and mark book-specific details "unverified".

**Purchases:** Géron, Raschka (Manning PDF), Huyen, DDIA 2e, Konieczny, *Storytelling with Data*. One week before a book's first step, remind me in `/plan` and check the current price and format first.

## Interview pauses (`/pause`, `/resume`)

`/pause interview <company/role>`:
1. Write `Paused: <date> — interview <company/role>` at the top of "Study sequence" in `progress.md`.
2. Ask for the job post (or read it). Map its 5–8 skills to my progress: strong / review / gap.
3. Write the prep plan in `interview-practice/mock/<date>-<company>.md`: review items from my own notes, 5–10 practice questions (platform links), 3–5 concept questions, 2–3 STAR prompts, a short project pitch. Gaps get a one-page crash note, not a new course.
4. Run it with `/practice` and `/mock` until I say the interview is done.

`/resume`: remove the `Paused` line, log `Paused <from>–<to> (<company>)` under the sequence, ask (optional) how it went, turn unanswered questions into recall items, start with overdue recalls, then continue the step I left.
