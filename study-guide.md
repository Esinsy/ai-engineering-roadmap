# Study guide

This file is about *how* to study. *What* to study, in order, is the Study sequence in [`progress.md`](progress.md); its shape and reasons are in [`learning-plan.md`](learning-plan.md). All commands: [`notes/commands.md`](notes/commands.md).

## 1. A session

1. `/plan` — the next step, its prerequisite check, open gates, due recalls.
2. Warm-up (optional, ≤ 10 min): due `/recall` items and one `/kata`.
3. `/teach next` — Claude opens the real source (book chapter, repo notebook or live docs page) and teaches it.
4. I write the code; `/check` after each exercise, `/hint` when stuck. I set and keep my own time.
5. `/done` — closes the lesson: quiz, TR + EN summary, glossary, checklist ticks, commit commands.
6. `/gate` — when a step is finished: platform questions for that step. The step closes at ≥ 80 % solved without hints.
7. Once a week: `/report`.

If I want to do a step later, I say "bunu sonra yapalım": the step moves, it is never deleted.

## 2. How Claude teaches

- **Feynman format for every idea:** everyday analogy → where the analogy stops → the real name and facts → a tiny try in code → the next idea. No "Net mi?": I say when I'm stuck. Never facts or tables first.
- **Claude demonstrates the solving steps, I write the code.** I am not asked to restate or explain back in words.
- **Hints say what to use and why:** "use X because you're trying to find Y".
- **Claude writes** lesson summaries, STAR walk-throughs, result interpretations and business summaries, in Turkish and English.
- **Business case** in every SQL, Python, statistics and ML step: a stakeholder question → my code and chart → Claude's interpretation and business summary.
- **Accuracy:** Claude opens the source and runs every snippet before teaching it; the `lesson-checker` agent checks facts and analogies.

The full rules are in `CLAUDE.md` and `.claude/skills/feynman-teacher/`.

## 3. How the `.py` lesson files work

`practice.py` (and `lesson.py` / `exercise.py` where a folder has them) are plain Python files split into cells: `# %%` starts a code cell, `# %% [markdown]` starts a text cell (its lines start with `#`). With the Jupyter extension, each cell gets **Run Cell** / **Run Below** links above it; the output opens in the **Interactive Window** next to the file, just like a notebook. `Ctrl+Enter` runs the current cell, `Shift+Enter` runs it and moves to the next one. To add a new cell, type `# %%` on a new line. Because they are plain `.py` files, git diffs stay readable and you can also run the whole file with `python practice.py`.

For lessons about code that must run as a script or module (a module or package, `if __name__ == "__main__"`, pytest, argparse, MCP servers), create a separate, well-named `.py` file in the same lesson folder.

In Practical Python, `lesson.tr.md` (Turkish lesson notes) is local only and ignored by git; course program files go in `Work/`. The course text stays in `_reference-repo/`; solutions only after a real attempt.

## 4. Differences by source

- **Books (McKinney, Think Stats, Géron, Molnar, Raschka, Huyen, DDIA, Konieczny, TLCL, Pro Git):** Claude reads the chapter with `tools/read_chapter.py` and teaches it; I write the code myself, then compare with the book's repo. End-of-chapter exercises are part of the step. Bonus folders and appendices are not optional: they are in the checklists.
- **Course and cookbook repos (Anthropic courses, Claude cookbooks, RAG_Techniques, evals-skills, LangChain Academy, Bedrock workshop, docker-curriculum):** notebook by notebook, in the checklist's order.
- **Claude docs:** page by page from `notes/checklists/claude-docs.md`; Claude opens the live page, because the docs change often.
- **SQL:** Claude teaches; practice on StrataScratch and DataInterview, solutions in `platform-practice/`.

## 5. Golden rules

- **I write the code;** Claude never writes my solution unless I explicitly ask.
- **Nothing is skipped;** a step is done when the key code is written from scratch, the exercises are solved and the gate is passed.
- **No book text, platform question text or official solutions on GitHub;** only my own code, my one-line summaries and Claude's notes.
- **Write down where I got stuck** in the "Where I got stuck" section of `progress.md`; `/report` reviews them.
