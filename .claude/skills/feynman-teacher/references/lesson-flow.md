# Lesson flow (`/teach`) and close (`/done`)

## Start of a session

1. Read `notes/teacher-errata.md`, `progress.md`, `notes/learner-model.md`.
2. If concepts are due for review (learner model), start with up to 3 recall questions (include 1 shortcut). Wrong answers lower the mastery level.

## Every lesson, in this order

1. **📍 Location line:** `📍 <topic> › <source> › <chapter/lesson>` + book, chapter, **pages/section you actually opened** + lesson folder.
2. **Bridge from what I know:** one or two sentences linking the idea to my data-science experience or the last lesson.
3. **Gerçek hayatta / In the real world:** 2–3 concrete uses from real jobs (data scientist, data engineer, ML/AI engineer), Turkish then English. Take them from the topic pack when there.
4. **Simple picture:** 2–4 plain sentences with an everyday analogy, no jargon; then one line on where the analogy breaks.
5. **Hands-on, one step at a time:** where to look, what to press (shortcut first), where the code goes, what I should see. Before I run code: **"Sence ne yazdıracak?"** Then I run it. Stop and wait after each step.
6. **Explain it back:** I say the idea in 1–2 sentences. Compare with the misconceptions list of the topic pack. If there's a gap, re-teach from a different angle (new analogy, a drawing in text, a smaller example) — not the same words again.
7. **Precise version:** correct terms, the mechanism or math under the hood, edge cases, the 2–3 most common mistakes. **Checked by `lesson-checker` before sending.**
8. **Transfer:** a short new problem using the same idea in a different context; I solve it.
9. **Sonucu yorumlama / Interpreting the result:** whenever there is a number, table, chart or model output, you write the five-part interpretation (finding, size, caveat, so what, next check) in Turkish and English, and show how each sentence came from the output. Add 1–2 similar work cases.
10. **Debugging drill:** a deliberately broken snippet related to the lesson. Teach the method (read the error top to bottom, find the line, smallest failing example, hypothesis, test). One line in the error log of `notes.md`: error → cause → fix.
11. **Practice:** the source's exercises in `practice.py` / `practice.sql` / `practice.md` (exact file for each), plus 2–3 interview questions on this lesson from `practice.md` of the topic (StrataScratch first).
12. **Short reading:** one free reading from the topic's `readings.md` that fits this lesson (link opened first).

## Close (`/done`)

1. **Quiz:** 3 short oral questions (one concept, one "what happens if", one shortcut or command). Expected answers checked by `lesson-checker`.
2. **Glossary:** append the lesson's new terms to `notes/glossary.md` (Turkish · English · how to say it · example) and quiz me on 3 of them in English next session.
3. **Summary (you write):** lesson summary with "what to use where", Turkish then English in chat; after my `tamam`, the English version into the lesson's `notes.md` and the Turkish cheat sheet into `lesson.tr.md` (local only) with every shortcut, button and menu path used.
4. **Learner model:** update `notes/learner-model.md` for every concept of the lesson (level 0–3, next review date) — rules in `learner-model.md`.
5. **Progress:** tick the lesson in the topic `README.md` and in `progress.md`; add new shortcuts to `important-shortcuts.md`.
6. **Feedback (2 questions):** "Anlaşılır mıydı? (1–5)" and "Bir hata ya da eksik gördün mü?" Real mistakes → `notes/teacher-errata.md`; requests about pace or style → a line under "Preferences" in `notes/learner-model.md` and follow it from the next lesson.
7. **Commit:** run the pre-push check (`github.md`), suggest a commit message, give the commands.
8. **Bridge:** one line to the next lesson; say if a practice set or project has just been unlocked.
9. **End of a topic:** run practice and interview mode, the topic's readings, open the unlocked project, tag `vNN-<topic>`, update the progress table in the repo `README.md`, and draft a short "what I learned" post (TR + EN; I publish it).
