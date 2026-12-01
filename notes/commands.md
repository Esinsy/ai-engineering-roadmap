# Commands

Type these in Claude Code (VS Code panel). They also work without the `/`. Defined in `.claude/commands/`.

## Daily

| Command | What it does | When to use it |
|---|---|---|
| `/plan` | Week of the 16-week sprint, this week's goals, what's next, due recalls and katas, speed vs targets, purchase reminders | Start of every session |
| `/teach next` | Opens the next lesson of the current sprint week | Most sessions |
| `/teach <id>` | Opens a specific lesson: `/teach 1.4` (Practical Python), `/teach 02.3` (topic 02, group 3), `/teach 0.6`, `/teach G.3` | Jumping to a lesson |
| `/check` | Runs my code; if wrong, names the kind of mistake and its cause (never the fix); if right, time, a better way, when not to use it | After every exercise |
| `/hint` or `?` | Next hint, always "use X because you're trying to find Y"; levels 1→4, solution only after a real attempt | When stuck |
| `/done` | Closes the lesson: 3-question quiz, TR+EN summary, glossary, learner model, progress, commit commands | End of a lesson |

## Practice and speed

| Command | What it does | When to use it |
|---|---|---|
| `/practice [NN]` | Timed platform/interview questions (StrataScratch first): Claude shows the solving steps, I code | After a lesson group; speed sets |
| `/kata [name]` | 5–15 min drill: write common snippets from memory, timed | Warm-up, or a short day |
| `/recall` | Spaced-repetition review: due concepts and redo questions | Every few days (Claude also starts sessions with it) |
| `/mock <type>` | Full timed mock interview (`sql`, `python`, `ml`, `stats`, `system-design`, `behavioral`) | Before real interviews, later in the plan |

## Interviews interrupt the plan

| Command | What it does |
|---|---|
| `/pause interview <company/role> [job link]` | Freezes the plan, maps the job post to my skills (strong / review / gap), writes a short prep plan and runs it |
| `/resume` | Ends the pause, shifts the plan dates, turns unanswered interview questions into recall items, continues where I left off |

## Reading, projects, presenting

| Command | What it does |
|---|---|
| `/read <link or book chapter>` | Guided reading; Claude writes the reading notes |
| `/project` | The next unlocked project brief, or continue the current one |
| `/present` | Practise presenting a result to a business audience |

## Maintenance

| Command | What it does |
|---|---|
| `/prep-topic <NN>` | Builds and verifies the teaching pack of a topic before it starts |
| `/eval-teacher` | Tests the teacher skill on its scenarios and reports scores |

## Words that work without a command

- **"bu bölümü geçelim" / "bunu biliyorum"** — skip this part (marked `[-]`, no test).
- **"çözümü göster"** — show the full solution (only after a real attempt), line by line.
- **"daha yavaş" / "daha hızlı"** — change the pace; saved as a preference.
- **"yanlış anlattın"** — Claude re-checks against the source and answers with evidence.
