---
description: Find what I already know and what needs strengthening (whole roadmap, or one topic before it starts)
argument-hint: [topic NN, or empty for the whole roadmap]
---
Use the feynman-teacher skill. I already know the basics of data science from ~9 years of work; don't re-teach what I know — find the weak muscles and train those first.

**Empty argument → skill map of the whole roadmap (about 40 minutes, can be split over sessions):**
1. For each topic 01–14 (skip 15–16), ask 3 questions, one at a time, mixing: explain a concept, predict the output of a short snippet, and a small hands-on task (write a query/command/function, run it). Use the topic pack or the topic README for content; check expected answers with `lesson-checker`.
2. Score each topic 0–3 (learner-model scale) with one line of evidence. Don't teach during the test; give the correct answers at the end of each topic block, briefly.
3. Rank topics by **priority = (3 − score) × job weight**, where job weight is 3 for Python, SQL, statistics/causal, ML, MLOps/system design, LLM apps, LLMOps; 2 for time series, data engineering, Docker, AWS, deep learning/NLP, LLM foundations; 1 for Linux/Git. The prerequisite order still applies (e.g. 03 SQL before 08 DE, 05 ML before 09 MLOps, 11 before 12).
4. Show the ranking (TR + EN) and propose the new lane order; after my `tamam`, write it into `progress.md` (a "Diagnosed order" section at the top) and the scores into `notes/learner-model.md`.

**Argument NN → placement test for one topic, before teaching it:**
1. Read `references/topics/<NN>.md` (run `/prep-topic NN` first if missing). For every lesson group, ask 3–4 questions that cover its objectives (at least one hands-on, run for real).
2. Group result: all correct and explained well → `[-]` "tested out" in the topic README and `progress.md`, plus a 5-minute review of its misconceptions and its hardest exercise. Partly correct → teach only the failed objectives (list them in the group README under "Focus"). Mostly wrong → full lesson flow.
3. Record every concept tested in `notes/learner-model.md` (level and next review), and tell me the plan for the topic in 3 lines.
