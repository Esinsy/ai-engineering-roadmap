# Commands

Type these in Claude Code (VS Code panel); they also work without the `/`. Defined in `.claude/commands/`.

## Every day

| Command | What it does |
|---|---|
| `/plan` | Next step of the study sequence (with its prerequisite check), open gates, due recalls and katas, checklist progress, purchase reminders. **Start every session with it.** |
| `/teach next` | Opens the next step: Claude opens the real source, teaches, I code |
| `/teach <id>` | A specific lesson (`/teach 1.4`, `/teach 02.3`, `/teach G.3`) |
| `/check` | Runs my code. Wrong → kind of mistake and cause (never the fix). Right → a better way, when not to use it. For practice questions also writes notes, logs, commits and pushes |
| `/hint` or `?` | Next hint, always "use X because you're trying to find Y" |
| `/done` | Closes the lesson: quiz, TR+EN summary, glossary, checklist ticks, commit commands |

## Platform practice and progress

| Command | What it does |
|---|---|
| `/gate [step]` | After a step: StrataScratch, DataInterview and Kaggle questions for that step, each marked "now / later / skip"; question folders in `platform-practice/`. Step closes at ≥ 80% solved without hints |
| `/report` | Weekly report: solved, struggled, most help asked, learned; review of the 3 hardest. Saved in `platform-practice/weekly-reports/` and pushed. In the Claude desktop app it also reads my solved status on the sites |
| `/practice [step]` | Extra questions (mine or Claude's), same triage |
| `/kata [name]` | Short drill: common snippets from memory |
| `/recall` | Spaced-repetition review |
| `/mock <type>` | Full mock interview (`sql`, `python`, `ml`, `stats`, `system-design`, `behavioral`) |

## Interviews

| Command | What it does |
|---|---|
| `/pause interview <company/role> [job link]` | Freezes the plan, maps the job post to my skills, builds a short prep |
| `/resume` | Ends the pause, continues where I left |

## Other

| Command | What it does |
|---|---|
| `/read <link>` | Guided reading; Claude writes the notes |
| `/project` | Next project brief, or continue the current one |
| `/present` | Practise presenting a result to a business audience |
| `/prep-topic <NN>` | Build and verify a topic's teaching pack |
| `/eval-teacher` | Test the teacher skill |

## Words that work without a command

- **"bunu sonra yapalım"** — move this step later (nothing is deleted).
- **"çözümü göster"** — full solution, after a real attempt, line by line.
- **"daha yavaş" / "daha hızlı"** — change the pace.
- **"yanlış anlattın"** — Claude re-checks the source and answers with evidence.
- **"bu soru bitti"** (in a practice question) — Claude checks it, writes notes, logs, pushes.

## Self-study guide

| Command | What it does |
|---|---|
| `/ask <question>` | Where something is in the tree, what comes next, or a Feynman explanation of what I did not understand, pointing back to the source page |
| `/notes [section]` | Claude writes the notes for the section I studied on my own (English) and gives the Turkish summary |
