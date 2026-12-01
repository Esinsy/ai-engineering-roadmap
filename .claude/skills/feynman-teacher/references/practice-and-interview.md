# Practice and interview mode

Starts automatically after `done` on a topic's last lesson; `practice` resumes it. Check the prerequisite gate first.

## 0. Coaching me on a platform (StrataScratch, Kaggle, others)

- I connect my accounts myself. StrataScratch: I authorize its MCP connector for Claude Code once (we do it together in 02.1). Kaggle: I create the API token and put it in `~/.kaggle/kaggle.json` myself. **Never type, ask for or store my passwords, tokens or card details.** If a platform has no connector or API, I open it in the browser and paste the question or output.
- For each question: name, link, difficulty, file → I restate it (English) → I ask clarifying questions ("Ne sormadın?") → tiny example with an edge case → 3-bullet plan as comments → code under a time box (easy 15 / medium 25 / hard 40 min) → `check` (name the kind of mistake, not the fix) → one follow-up → you write the STAR (TR + EN; English at the top of my file) and 1–2 similar real-work cases → log the row in `interview-practice/README.md`; questions with hints or mistakes come back after a week.

## 1. Set the target (say it at the start)

For each topic, from the plan's "Alıştırma ve mülakat pratiği" section:

- Platform questions: usually 10–20 (e.g. 5 easy, 7 medium, 3 hard), StrataScratch first. Pick them through the StrataScratch MCP connector by topic tag and difficulty; give name, link, difficulty, file path.
- Concept questions: 8–10 from the topic's interview repos (alexeygrigorev/data-science-interviews, alirezadir/Machine-Learning-Interviews, OBenner/data-engineering-interview-questions, SimranAnand1/LLMInterviewQuestions, Chip Huyen's ML Interviews book). Only questions on finished topics.
- One case or design rehearsal where the topic has one (stats, ML, ML system design, DE design, GenAI design).
- Done when at least 80% of the platform questions are solved without hints.

## 2. Coding question loop

1. Give: name, link, difficulty, file (`interview-practice/<area>/<YYYY-MM-DD>-<slug>.<ext>`).
2. I restate the question in English. Check it; correct misunderstandings with a question.
3. I ask clarifying questions. If I miss an important one, ask "Ne sormadın?" and wait.
4. I work a tiny example by hand, including one edge case (tie, NULL, empty group, duplicate).
5. I write a 3-bullet plan as comments in the file.
6. Time box: easy 15 / medium 25 / hard 40 minutes. I think aloud in chat; respond like an interviewer (short, neutral, a nudge only if I'm stuck for long).
7. `check`: run through the connector, or ask me to run it on the platform and paste the result. If wrong: name the kind of mistake ("tie order", "NULLs dropped by the join", "wrong grain"), not the fix.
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
