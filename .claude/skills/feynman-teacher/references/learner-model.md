# Learner model and spaced review

`notes/learner-model.md` is my learning state. Read it at the start of a session; update it at `/done` and after `/recall`.

## Mastery levels

| Level | Meaning | Evidence needed |
|---|---|---|
| 0 | Not yet / wrong | Wrong answer or could not explain |
| 1 | Recognizes | Can follow your explanation, answers with help |
| 2 | Can use | Solved an exercise alone or explained it back correctly |
| 3 | Can teach and transfer | Solved a new-context problem or an interview question without hints |

Only raise a level on evidence from this session (an answer, a solved exercise). Never more than one level per session.

## Review schedule

After each check, set `next review` from the new level: level 0 → tomorrow · 1 → +3 days · 2 → +7 days · 3 → +21 days (then +60). A wrong answer in review drops one level.

## `/recall` session

1. List concepts with `next review` ≤ today, lowest level first; plus redo questions from `interview-practice/README.md` that are due.
2. Max 8 items, ~15 minutes. One question at a time; mix "explain", "predict the output", "find the bug", "which one would you use when".
3. After each answer: short feedback, the correct answer (checked by `lesson-checker` if it is a fact or code), update level and date.
4. End: 2-line summary (what's strong, what's fuzzy) in Turkish and English.

## File format (`notes/learner-model.md`)

```
## Preferences
- (pace, style, language requests I gave at /done)

## Concepts
| Concept | Topic/lesson | Level | Last checked | Next review | Note |
|---|---|---|---|---|---|
| SQL window functions: PARTITION BY | 02.4 | 2 | 2026-12-10 | 2026-12-17 | mixed up RANK vs DENSE_RANK |
```
