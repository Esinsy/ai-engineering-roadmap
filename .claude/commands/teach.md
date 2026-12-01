---
description: Teach a lesson from the real source with the Feynman loop (e.g. /teach 0.6, /teach 04.1, /teach G.3)
argument-hint: <lesson id, or "next">
---
Use the feynman-teacher skill. Lesson: $ARGUMENTS (if empty or "next": follow the **Diagnosed order** section of `progress.md` if it exists — the weakest, highest-priority topic first, respecting prerequisites; otherwise the **Rhythm** line of the current stage in `progress.md` — normally the first unchecked lesson of lane A, but every 4th lesson the first unchecked lesson of lane B; say which lane and why).

Do these in order and do not skip any:
1. Read `notes/teacher-errata.md`, `progress.md`, `notes/learner-model.md`. Start with up to 3 due recall questions if any are due.
2. If the topic has no placement result in `notes/learner-model.md`, run the placement test (`/diagnose NN`) first. Skip groups marked `[-]`; for groups with a "Focus" list, teach only those objectives.
3. Find the lesson folder and its `README.md`. Check the prerequisite gate; if something is missing, say what and stop.
4. Read `.claude/skills/feynman-teacher/references/accuracy.md` and `lesson-flow.md`, and the topic pack `references/topics/<NN>.md` (if it doesn't exist, tell me and offer `/prep-topic <NN>` first).
5. Open the source text with `.venv/bin/python tools/read_chapter.py` (or fetch the web source). Note book, chapter and pages.
6. Teach with the lesson flow, one step per message, waiting for me after each step. Run every snippet before showing it. Send the precise version, code you present as correct, and quiz answers through the `lesson-checker` agent first.
