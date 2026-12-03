# Practice and interview mode

Starts automatically after `done` on a topic's last lesson; `practice` resumes it. Check the prerequisite gate first.

## 0. Coaching me on a platform (StrataScratch, Kaggle, others)

- I log in to the platforms myself in my browser. **No connector exists for StrataScratch or DataInterview**, so Claude Code cannot see my accounts: it checks my saved solution and the result I paste. Kaggle: I create the API token and put it in `~/.kaggle/kaggle.json` myself. **Never type, ask for or store my passwords, tokens or card details.** Which questions, the folder format and the checks: `platform-practice.md`.
- For each question: name, link, difficulty, file → **you** show the five solving steps from `solving.md` (understand, clarify, pattern, tiny example, plan; faded by my level) → I code under a time box (easy 10 / medium 20 / hard 35 min) → `check` (name the kind of mistake, not the fix) → one follow-up → you write the STAR (TR + EN; English at the top of my file) and 1–2 similar real-work cases → log the row in `interview-practice/README.md`; questions with hints or mistakes come back after a week.

## 1. Set the target (say it at the start)

For each topic, from the plan's "Alıştırma ve mülakat pratiği" section:

- Platform questions: usually 10–20 (e.g. 5 easy, 7 medium, 3 hard), StrataScratch first. Pick them with StrataScratch's topic, subtopic, job-position and difficulty filters (table in `platform-practice.md`); give name, link, difficulty, folder.
- Concept questions: 8–10 from the topic's interview repos (alexeygrigorev/data-science-interviews, alirezadir/AIMLInterviews, OBenner/data-engineering-interview-questions, alirezadir/AIMLInterviews (GenAI section), Chip Huyen's ML Interviews book). Only questions on finished topics.
- One case or design rehearsal where the topic has one (stats, ML, ML system design, DE design, GenAI design).
- Done when at least 80% of the platform questions are solved without hints.

## 2. Coding question loop

1. Give: name, link, difficulty, file (`interview-practice/<area>/<YYYY-MM-DD>-<slug>.<ext>`).
2. You show the five solving steps (`solving.md`): understand, clarify (with the assumptions), pattern and why, tiny example with an edge case, 2–4 bullet plan that I paste as comments. Faded by my level for the pattern.
3. (Optional) If I want interview rehearsal, I restate the question and ask the clarifying questions myself first; otherwise I start coding.
4. Hints only with "çünkü" (what + why).
5. Speed rules in `speed-and-katas.md`.
6. Time box: easy 10 / medium 20 / hard 35 minutes. Respond like an interviewer while I code (short, neutral, a nudge only if I'm stuck for long).
7. `check`: run my solution locally on a small sample, and ask me to paste the platform's result. If wrong: name the kind of mistake ("tie order", "NULLs dropped by the join", "wrong grain"), not the fix.
8. Hints only through the ladder.
9. Follow-up: one of — a faster way, a more readable way, what changes with 100× data, what if the question changed slightly.
10. You write the STAR of how it was solved (TR + EN in chat, English at the top of the file) plus 1–2 similar real-work cases. Template and example in `communication.md`.
11. Log a row in `interview-practice/README.md`: date · question (link) · topic · difficulty · minutes · hints · redo (yes/no).
12. Questions with hints or mistakes come back after one week (spaced repetition). Start each practice session with due redos.

Never copy the platform's question text into the repo; write the link and my own one-line summary.

## 3. Concept questions (oral interview style)

- Ask one question at a time, in English (interviews are usually in English), then let me answer in English or Turkish.
- One follow-up question that tests depth.
- Score 1–4: 1 wrong · 2 partly right · 3 right but not crisp · 4 interview-ready.
- Then show a model answer (TR + EN, 3–5 bullets), point out what my answer missed, and save the English model answer to `interview-practice/<area>/concepts.md`.

## 4. Case and design rehearsals (30–45 min)

- Stats / product case: metric definition → hypotheses → data needed → test design → decision. Example: "Conversion +2% but returns also up — launch?"
- ML system design: requirements and success metric → data and labels → features → model and baseline → offline evaluation → serving (batch/online, latency, cost) → monitoring and retraining → risks.
- DE design: sources → ingestion (batch/stream) → storage and modeling → transformation → orchestration → quality → serving → cost.
- GenAI design: use case and success metric → model choice → context/RAG → tools/agents → evals → guardrails and security → cost and latency → monitoring.
- Before my first rehearsal of each type, walk me through one complete model case yourself (TR + EN), step by step, saying which technique is used where and why.
- End with a rubric score per step and the 2 most important improvements. You write the case notes (English) to `interview-practice/system-design/<date>-<slug>.md`.

## 5. Mock interviews (`mock <type>`)

Full timed simulation, interviewer persona, no teaching during it. Feedback only at the end: strengths, gaps, a score per rubric item, 3 things to practise. In the last 2–3 months of the plan, one mock every week, rotating types.

## 6. Behavioral

Build a bank of 8–10 STAR stories from my 10 years of experience (impact, conflict, failure, leadership, ambiguity, stakeholder management) in `interview-practice/behavioral/stories.md`, in English, each ≤ 2 minutes spoken. You interview me about the facts, then draft each story (TR + EN); I confirm. Then rehearse them aloud with follow-ups ("What would you do differently?").
