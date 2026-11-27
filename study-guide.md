# Study guide

This file is about *how* to study. *What* to study is in `progress.md`; details and the folder tree are in `learning-plan.md`.

## 1. Why this order?

Each step builds on the previous one. Skip one and you get stuck on the next.

1. **The Python language** (`01-python/`, Real Python Basics → Intermediate): control flow, data structures, functions, OOP, modules, debugging, testing.
2. **Python for data** (`01-python/real-python/data-science/`): pandas, NumPy, matplotlib, statistics.
3. **Classical ML** (`03-machine-learning/`, Géron Chapters 1–9): scikit-learn, an end-to-end project, classification, trees, ensembles, dimensionality reduction, clustering.
4. **Deep learning** (Géron Chapters 10–13): PyTorch, training deep nets, CNNs, RNNs.
5. **LLMs from the inside** (`04-llm/`, Raschka): tokenizer, attention, GPT, pretraining, fine-tuning, LoRA.
6. **Advanced deep learning** (Géron Chapters 14–19): transformers with Hugging Face, speed-ups, generative models, RL.
7. **Using LLMs** (`05-claude/`: Claude API, MCP, agents, evals): building and measuring a real product. This is where the Data Scientist–PM role gets its edge.

Two lanes run alongside:
- **KodeKloud** (`02-kodekloud/`): Linux, shell and git first, then Docker; Claude Code, prompt engineering, MCP, agent and (optionally) Kubernetes courses as their stage comes up.
- **Claude Code** (`05-claude/`): in each stage you learn one feature and apply it to your own project in `claude-code-lab/`.

## 2. Source order (summary)

| Stage | Main source | Alongside |
| --- | --- | --- |
| 1. Python | RP Python Basics → Intermediate | Claude 101 · KodeKloud Linux Basics, Shell Scripts, Git |
| 2. Python for data | RP Data Science Core Skills | Claude Code 101 · KodeKloud Claude Code For Beginners (1–4) · RP CLAUDE.md · KodeKloud Docker · EDA project |
| 3. Classical ML | Géron 1–9, Appendix C | Agent Skills · Subagents |
| 4. Deep learning | Géron 10–13, Appendix A | Karpathy · Prompt Engineering · KodeKloud CC (5–6) · Loop Engineering · Claude Code in Action |
| 5. LLM from scratch | Raschka setup, Appendix A, 1–7, Appendices D/E/B | RP and Academy Claude API · Academy and KodeKloud MCP |
| 6. Advanced DL + agents | Géron 14–19, Appendices B/D/E/F | AI Agents Fundamentals · plugins, headless · Kubernetes (optional) · portfolio project |
| 7. Advanced Python | RP Advanced Python | as needed |

## 3. The lesson loop (VS Code + Claude Code)

Screen layout: the source on the left in the browser (Real Python, KodeKloud, Academy or the book), VS Code on the right (code + Claude Code panel).

1. **Where am I?** Ask Claude Code: `What's next?`
2. **Quiz (when starting a new Real Python path):** take the path's quiz. Mark the lessons you pass easily as `[-]` in the README and skip them.
3. **Watch/read and type:** type the code yourself into the lesson folder's `lesson.py`; don't copy-paste. Add a heading for each section.
4. **Get a review:** `Review my code. If there's a bug, give a hint, don't write the fix. Then hint at how to write it better.`
5. **Practice with your own data:** do the exercises in `exercise.py`. In its "With my own data" section, apply the idea once more using a dataset from `data/`.
6. **Summarize:** 3 bullets in your own words in `notes.md`.
7. **Test:** `Quiz me with 3 questions on this lesson.`
8. **Save:** `Update the README and progress.md, suggest a commit message.` You make the commit.

### How the `.py` lesson files work

`lesson.py` and `exercise.py` are plain Python files split into cells: `# %%` starts a code cell, `# %% [markdown]` starts a text cell (its lines start with `#`). With the Jupyter extension, each cell gets **Run Cell** / **Run Below** links above it; the output opens in the **Interactive Window** next to the file, just like a notebook. `Ctrl+Enter` runs the current cell, `Shift+Enter` runs it and moves to the next one. To add a new cell, type `# %%` on a new line. Because they are plain `.py` files, git diffs stay readable and you can also run the whole file with `python lesson.py`.

For lessons about code that must run as a script or module (a module or package, `if __name__ == \"__main__\"`, pytest, argparse, MCP servers), create a separate, well-named `.py` file in the same lesson folder.

### Differences by source

- **Books (Géron, Raschka):** read the section first, then write the code yourself without opening the repo's notebooks. When stuck, look at the reference repo (`_reference-repo/`, ignored by git). End-of-chapter exercises go into `exercise.py`. Raschka's `bonus/` folders are optional; Appendix C (solutions) only after your own attempt.
- **KodeKloud (`02-kodekloud/`):** watch a lesson, then solve its lab; the lab is the core, not the video. A topic isn't done until you've solved its lab. After each lab, write the important commands and what each one does (one line each) in the module's `practice.md`; this becomes your own cheat sheet. Try them in your own Mac terminal too. In `notes.md`, don't transcribe the video; write 3 bullets answering "why?" (e.g. how is a container different from a VM?). After the Docker course, write a `Dockerfile` for your EDA project.
- **Claude courses:** each section's `notes.md` lists its lessons. Apply the feature you learned the same day in the matching task in `05-claude/claude-code-lab/`. In the API and MCP courses, write code in `lesson.py`.

## 4. Ready-made prompts for Claude Code

| When | What you type |
| --- | --- |
| Start of session | `What's next?` |
| A concept is unclear | `Explain <concept> briefly with a data science example.` |
| Code fails | `Don't explain the error; give me a hint on where to look.` |
| Code works | `Review my code, don't write the solution, hint at how to write it better.` |
| Tensor/shape errors | `Ask me to predict the tensor shape after each line, then check.` |
| Lesson done | `Quiz me with 3 questions on this lesson.` |
| End of session | `Update the README and progress.md, suggest a commit message.` |
| You really want the solution | `Show the solution and explain it line by line.` |

## 5. Golden rules

- **At least 70% of the time writing code, at most 30% watching or reading.**
- **Quiz first:** watching a video on a topic you already know is wasted time.
- **Don't let Claude write the solution:** if you're stuck for 20 minutes, ask for a hint; if that's not enough, ask for the next one.
- **Repeat with your own data:** a topic isn't done until you've applied it to your own data once.
- **Commit at the end of every session.**
- **Write down where you got stuck:** in `notes.md` and in the "Where I got stuck" section of `progress.md`. Revisit them now and then.

## 6. A sample session (~1.5 hours)

| Time | What you do |
| --- | --- |
| 0–10 min | `What's next?`, quiz if needed |
| 10–40 min | Watch/read, type the code into `lesson.py` |
| 40–65 min | Review with Claude Code, fix, repeat with your own data |
| 65–80 min | Fill in `notes.md`, 3-question quiz |
| 80–90 min | Update README and `progress.md`, commit |
