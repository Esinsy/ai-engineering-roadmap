---
description: Build and verify the teaching pack of a topic before it starts (references/topics/NN.md)
argument-hint: <topic NN>
---
Use the feynman-teacher skill. Build `.claude/skills/feynman-teacher/references/topics/$ARGUMENTS.md` (follow the format of `topics/03.md`).

1. Read the topic `README.md`, `readings.md`, `practice.md`, `projects.md` and the topic's section in `references/curriculum.md`.
2. Check the sources: `.venv/bin/python tools/read_chapter.py list` and `toc <book>`. If a book is missing from `tools/books.json` but is in `_books/`, add it (pdf: path + outline from the PDF bookmarks; notebooks/text: a glob). If a paid book is missing, list it in the pack as "not available yet" and plan lessons from free material.
3. For each lesson group, read the actual chapters and write: learning objectives (3–5, checkable), the chapters with page ranges, prerequisite concepts, misconceptions to catch (from the text and common errors), 3 explain-back/check questions with expected answers, 1 transfer problem, real-world uses (TR + EN, from data science / data engineering / ML jobs), exercises mapped to files, and the reading from `readings.md` that fits.
4. Send every factual claim and expected answer through `lesson-checker`; fix FAILs.
5. Show me a short summary of the pack and save it after my `tamam`. Update the lesson-group READMEs if the chapter list or page ranges were wrong.
