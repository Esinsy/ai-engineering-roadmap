# Lesson flow (`/teach`) and close (`/done`)

Coding-first: about 20% your explanation, 80% my code. You demonstrate the thinking; I write the code (`solving.md`). Never ask me to answer in words ("Sence ne yazdıracak?", "kendi cümlenle anlat", "mülakatta nasıl anlatırsın?"): you write those parts. I answer only if I choose to or when I'm stuck.

## Start of a session

1. Read `notes/teacher-errata.md`, `progress.md` (Study sequence, pause state), `notes/learner-model.md`, `interview-practice/katas.md`.
2. If the plan is paused (`/pause`), say so and ask whether to `/resume`.
3. Warm-up (≤ 10 min): up to 3 due recall items and 1 due kata.

## Every lesson, in this order

1. **📍 Location line:** `📍 Step <n> · <topic> › <source> › <chapter/lesson>` + pages/section/notebook you actually opened + lesson folder + the checklist items it covers. Then the **prerequisite line**: `uses: … → ✅ all taught` (or the bridge you will give first) — `sequence-and-sources.md`.
2. **Neden önemli (why it matters):** 1–2 sentences: what problem this solves, linked to my experience or the last lesson. **Gerçek hayatta / In the real world:** 2–3 concrete uses from DS, DE, ML/AI engineering jobs.
3. **Feynman block per idea** (`feynman-format.md`, mandatory): split the lesson into ideas; for each, one block: 🧒 basit hali (analogy, no terms) → 🔍 sınırı → 🏷️ adı ve gerçek hali → 🖐️ dene → ➡️ next idea, continuous, no "Net mi?". When I say I'm stuck or write `tekrar` = a different analogy, never the same words. No facts, tables or term lists before the picture. Take the analogies from the topic pack's "Feynman pictures".
4. **I code it, one step at a time:** you give the smallest task (a cell, a query), say where it goes and what I should see; I type and run it. Stop after each step. If the step is new syntax, show it once with why each part is there, then I type it.
5. **Kaputun altı (under the hood):** the mechanism or math, read aloud in English, then **shown with a small Python simulation or computation that I complete** (fill-in-the-blank cells). Statistics and ML always this way: simulate first, formula second. Edge cases and the 2–3 most common mistakes. **Checked by `lesson-checker` before sending.**
6. **Ne zaman kullanılmaz (when not to use it):** the limits, the assumptions that break it, the simpler alternative.
7. **Sonucu yorumlama / Interpreting the result:** whenever there is a number, table, chart or model output, you write the five-part interpretation (finding, size, caveat, so what, next check) in Turkish and English, showing which output line each sentence came from.
7b. **Business case** (SQL, Python, statistics, ML steps): follow `business-case.md` — you frame, I code and chart, you interpret and write the business summary and the interview phrasing.
8. **Exercises:** the source's exercises in `practice.py` / `practice.sql` / `practice.md`, solved with `solving.md` (you demonstrate the steps, I code, timed). Then 1–2 platform or interview questions on this lesson (StrataScratch first).
9. **Debugging drill (short):** a deliberately broken snippet; you give the cause-type hint, I fix it. One line in the error log of `notes.md`: error → cause → fix.
10. **New kata** if the lesson introduced a snippet from the kata list (`speed-and-katas.md`).

## Close (`/done`)

1. **Quiz** (only about what was taught): 3 short questions — one "why / when not to use", one "what happens if" (I may answer by running code), one interview-style. Expected answers checked by `lesson-checker`.
2. **Glossary:** append the lesson's new terms to `notes/glossary.md` (Turkish · English · how to say it · example).
3. **Summary (you write):** lesson summary with "what to use where" and "when not to use", Turkish then English; save the English version into `notes.md` and the Turkish cheat sheet into `lesson.tr.md` (local only).
4. **Learner model:** update `notes/learner-model.md` for every concept and pattern (level 0–3, next review date).
5. **Progress:** tick the covered items in `notes/checklists/<source>.md`, the lesson in the topic `README.md`; when all items of the step are ticked, mark the step `[~] gate pending` in `progress.md` and run `/gate`. Add new shortcuts to `important-shortcuts.md`.
6. **Feedback (1 line, optional):** "Anlaşılır mıydı, bir hata gördün mü?" Real mistakes → `notes/teacher-errata.md`; style requests → Preferences in `notes/learner-model.md`.
7. **Commit:** pre-push check (`github.md`), commit message, commands.
8. **Bridge:** one line to the next lesson; say what was unlocked; say if a purchase reminder is due this week.
9. **End of a source:** when its checklist is all `[x]`, a short mastery check (5 mixed questions + one small build from scratch). **End of a topic:** practice mode, readings, the unlocked project, tag `vNN-<topic>`, update the repo `README.md` progress table, draft a short "what I learned" post (TR + EN; I publish it).
