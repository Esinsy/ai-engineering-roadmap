# 13 · LLM applications: prompting, RAG, agents, evals

Build reliable LLM applications with the Claude API: prompts, tools, retrieval, agents and evaluation.

Status: Not started · Prerequisites: 12 LLM foundations

## Sources

- [Anthropic — Prompt Engineering Interactive Tutorial](https://github.com/anthropics/prompt-eng-interactive-tutorial) — free notebooks
- [anthropics/claude-cookbooks](https://github.com/anthropics/claude-cookbooks) — current API, tool use, RAG and eval recipes (first choice)
- [Anthropic Academy](https://anthropic.skilljar.com/) — Claude API and MCP courses
- [anthropics/courses](https://github.com/anthropics/courses) — archived Aug 2026 (read-only); still useful for API basics, prompting, evals, tool use
- [claude-cookbooks](https://github.com/anthropics/claude-cookbooks) — recipes
- [Maxime Labonne — llm-course (LLM Engineer part)](https://github.com/mlabonne/llm-course) — free

Book PDFs go in `_books/` inside this folder. It is git-ignored: books are never published, only linked.

## Environment

Claude API key stored in a local `.env` (git-ignored, never committed).

## Lesson groups

Start a group in Claude Code with `teach 13.<group number>` (e.g. `teach 13.1`). One lesson = one chapter or module of the source.

| # | Folder | Chapters | You learn |
|---|---|---|---|
| 13.1 | [`01-prompt-engineering/`](01-prompt-engineering/) | Prompt Engineering Interactive Tutorial (9 chapters + appendix) | Structure, roles, XML tags, output format, chaining |
| 13.2 | [`02-claude-api/`](02-claude-api/) | anthropics/courses: API Fundamentals → Real World Prompting → Prompt Evaluations → Tool Use | API, real prompts, evaluation, tool use |
| 13.3 | [`03-recipes/`](03-recipes/) | claude-cookbooks: capabilities → tool_use → agents → skills | Classification, RAG, summarization, text-to-SQL, sub-agents |
| 13.4 | [`04-rag-and-vector-search/`](04-rag-and-vector-search/) | llm-course: Vector Storage → RAG → Advanced RAG | Embeddings, chunking, hybrid search, reranking |
| 13.5 | [`05-agents/`](05-agents/) | llm-course: Agents + Anthropic — Building effective agents | Workflow or agent; tool design |
| 13.6 | [`06-production/`](06-production/) | llm-course: Inference Optimization → Deploying → Securing LLMs | Cost, latency, prompt injection |

KodeKloud courses: `kodekloud-prompt-engineering/`, `kodekloud-mcp/`, `kodekloud-ai-agents/`.

## Also in this folder

- [`readings.md`](readings.md): papers, blogs, newsletters by subtopic
- [`practice.md`](practice.md): exercises and interview prep
- [`projects.md`](projects.md): projects with prerequisites, plus Kaggle ideas
