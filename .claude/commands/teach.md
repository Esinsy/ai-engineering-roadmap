---
description: Teach a lesson from the real source with the Feynman loop (e.g. /teach 0.6, /teach 03.1, /teach G.3)
argument-hint: <lesson id, or "next">
---
Use the feynman-teacher skill. Lesson: $ARGUMENTS (if empty or "next": the first lesson that is not done or skipped, following "Order (chosen)" in `progress.md`).

Do these in order and do not skip any:
1. Read `notes/teacher-errata.md`, `progress.md`, `notes/learner-model.md`. Start with up to 3 due recall questions if any are due.
2. Skip lessons marked `[-]`. If I say "bu bölümü geçelim" at any point, mark it skipped and go to the next lesson.
3. Find the lesson folder and its `README.md`. Check the prerequisite gate; if something is missing, say what and stop.
4. Read `.claude/skills/feynman-teacher/references/accuracy.md` and `lesson-flow.md`, and the topic pack `references/topics/<NN>.md` (if it doesn't exist, tell me and offer `/prep-topic <NN>` first).
5. Open the source text with `.venv/bin/python tools/read_chapter.py` (or fetch the web source). Note book, chapter and pages.
6. Start with the 📍 line and the links for this step from `STUDY-ORDER.md`. Teach with the lesson flow in one continuous flow (no "Net mi?"); wait only for my code or output in coding steps. Run every snippet before showing it. Send the precise version, code you present as correct, and quiz answers through the `lesson-checker` agent first.
