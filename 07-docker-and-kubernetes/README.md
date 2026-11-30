# 07 · Docker and Kubernetes

Understand what happens under each Docker command; package models and services as small, secure images.

Status: Not started · Prerequisites: 01 Linux and shell

## Sources

- [Nigel Poulton — Docker Deep Dive (2025 edition)](https://leanpub.com/dockerdeepdive) — paid e-book; code: https://github.com/nigelpoulton/ddd-book

Book PDFs go in `_books/` inside this folder. It is git-ignored: books are never published, only linked.

## Environment

Docker Desktop on the Mac + VS Code Container Tools; KodeKloud Docker labs after each group. Topic 01 (Linux) must be done first.

## Lesson groups

Start a group in Claude Code with `teach 07.<group number>` (e.g. `teach 07.1`). One lesson = one chapter or module of the source.

| # | Folder | Chapters | You learn |
|---|---|---|---|
| 07.1 | [`01-big-picture/`](01-big-picture/) | DDD: Containers from 30,000 ft → standards → installing Docker → The Big Picture | Containers vs VMs, OCI standards |
| 07.2 | [`02-engine-images-containers/`](02-engine-images-containers/) | DDD: The Docker Engine → Images → Containers | Image layers, registries, container lifecycle |
| 07.3 | [`03-containerizing-an-app/`](03-containerizing-an-app/) | DDD: Containerizing an App → multi-stage builds | A small, secure image that serves an ML model |
| 07.4 | [`04-compose/`](04-compose/) | DDD: Docker Compose | Database + API + Airflow together |
| 07.5 | [`05-networking-and-volumes/`](05-networking-and-volumes/) | DDD: Networking → Volumes and Persistent Data | Services talking, data that survives |
| 07.6 | [`06-security/`](06-security/) | DDD: Docker Security | Least privilege, image scanning, secrets |
| 07.7 | [`07-ai-and-optional/`](07-ai-and-optional/) | DDD: Docker Model Runner; Swarm and Wasm (optional) | Running local LLMs |

KodeKloud courses: `kodekloud-docker/` and `kodekloud-kubernetes/` (Kubernetes optional).

## Also in this folder

- [`readings.md`](readings.md): papers, blogs, newsletters by subtopic
- [`practice.md`](practice.md): exercises and interview prep
- [`projects.md`](projects.md): projects with prerequisites, plus Kaggle ideas
