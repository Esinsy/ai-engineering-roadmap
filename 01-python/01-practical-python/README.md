# Practical Python Programming (David Beazley)

Practical Python Programming by David Beazley — https://github.com/dabeaz-course/practical-python (CC BY-SA 4.0)

A text-and-exercise course for professionals who already know some programming. About 130 hands-on exercises, no videos. Original material © David Beazley, licensed CC BY-SA 4.0; the practice files in this folder are derivative work under the same license.

Status: Not started

## How this folder works

- `_reference-repo/`: a clone of the original course (notes, solutions). Ignored by git. Recreate with
  `git clone --depth 1 https://github.com/dabeaz-course/practical-python.git _reference-repo`.
- `Work/`: your working directory for the program files the course builds step by step (`pcost.py`, `report.py`, `fileparse.py`, `stock.py`, …) and the course data in `Work/Data/`. Run them from here: `cd Work && python report.py`.
- `NN-section/NN-lesson/practice.py`: one `# %%` file per lesson. Claude Code restates each exercise there and adds harder extra exercises with `assert` checks.
- `NN-section/NN-lesson/notes.md`: 3 bullets in your own words, and where you got stuck.

## Teacher loop (in Claude Code)

1. `teach 1.3` → a detailed explanation in Turkish, with examples, under-the-hood details and pitfalls, plus 1–2 check questions.
2. Solve the exercises in `practice.py` / `Work/`. Ask for hints; the solution is never written for you.
3. `check` → review, then the next exercise. At the end: `done` → README, `progress.md`, commit message.

## Sections (in order)

- [ ] `01-introduction-to-python/` — 1. Introduction to Python (7 lessons, 33 exercises)
- [ ] `02-working-with-data/` — 2. Working with Data (7 lessons, 26 exercises)
- [ ] `03-program-organization/` — 3. Program Organization (6 lessons, 18 exercises)
- [ ] `04-classes-and-objects/` — 4. Classes and Objects (4 lessons, 11 exercises)
- [ ] `05-the-inner-workings-of-python-objects/` — 5. The Inner Workings of Python Objects (2 lessons, 8 exercises)
- [ ] `06-generators/` — 6. Generators (4 lessons, 15 exercises)
- [ ] `07-a-few-advanced-topics/` — 7. A Few Advanced Topics (5 lessons, 11 exercises)
- [ ] `08-testing-logging-and-debugging/` — 8. Testing, Logging, and Debugging (3 lessons, 4 exercises)
- [ ] `09-packages/` — 9. Packages (3 lessons, 5 exercises)
