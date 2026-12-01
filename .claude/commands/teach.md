---
description: Teach a lesson from the real source with the Feynman loop (e.g. /teach 0.6, /teach 04.1, /teach G.3)
argument-hint: <lesson id, or "next">
---
Use the feynman-teacher skill. Lesson: $ARGUMENTS (if empty or "next": the first unchecked lesson in `progress.md`).

Do these in order and do not skip any:
1. Read `notes/teacher-errata.md`, `progress.md`, `notes/learner-model.md`. Start with up to 3 due recall questions if any are due.
2. Find the lesson folder and its `README.md`. Check the prerequisite gate; if something is missing, say what and stop.
3. Read `.claude/skills/feynman-teacher/references/accuracy.md` and `lesson-flow.md`, and the topic pack `references/topics/<NN>.md` (if it doesn't exist, tell me and offer `/prep-topic <NN>` first).
4. Open the source text with `.venv/bin/python tools/read_chapter.py` (or fetch the web source). Note book, chapter and pages.
5. Teach with the lesson flow, one step per message, waiting for me after each step. Run every snippet before showing it. Send the precise version, code you present as correct, and quiz answers through the `lesson-checker` agent first.
