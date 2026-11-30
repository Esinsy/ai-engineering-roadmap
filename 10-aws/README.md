# 10 · AWS for data and ML

Use AWS safely and cheaply: IAM, storage, data lake, SageMaker, serving and Bedrock.

Status: Not started · Prerequisites: 07 Docker, 09 MLOps

## Sources

- [AWS Workshops](https://workshops.aws) — free, self-paced
- [AWS documentation](https://docs.aws.amazon.com) — official
- [KodeKloud AWS playground](https://kodekloud.com) — sandbox included in your membership

Book PDFs go in `_books/` inside this folder. It is git-ignored: books are never published, only linked.

## Environment

AWS CLI and boto3 in the VS Code terminal. First step of lesson 1: a budget alarm on your own account. Prefer the KodeKloud sandbox.

## Lesson groups

Start a group in Claude Code with `teach 10.<group number>` (e.g. `teach 10.1`). One lesson = one chapter or module of the source.

| # | Folder | Chapters | You learn |
|---|---|---|---|
| 10.1 | [`01-cloud-fundamentals/`](01-cloud-fundamentals/) | AWS docs + KodeKloud sandbox | Accounts, IAM and least privilege, regions, cost and budgets, EC2, S3, VPC basics |
| 10.2 | [`02-aws-from-code/`](02-aws-from-code/) | AWS CLI and boto3 docs | Using AWS from the terminal and Python |
| 10.3 | [`03-data-in-the-cloud/`](03-data-in-the-cloud/) | S3, Glue, Athena docs + workshop | S3 data lake, SQL with Athena |
| 10.4 | [`04-ml-in-the-cloud/`](04-ml-in-the-cloud/) | SageMaker Immersion Day + Amazon SageMaker workshops | Training, tuning, endpoints, model monitoring |
| 10.5 | [`05-model-serving/`](05-model-serving/) | Lambda, ECR, ECS/Fargate docs | Deploying 09's FastAPI model as a container |
| 10.6 | [`06-generative-ai/`](06-generative-ai/) | Amazon Bedrock docs + workshop | Calling Claude through Bedrock, RAG |

Optional certification: Cloud Practitioner or AI Practitioner first; target Machine Learning Engineer – Associate (MLA-C02) and/or Data Engineer – Associate. Use each exam guide as a lesson checklist.

## Also in this folder

- [`readings.md`](readings.md): papers, blogs, newsletters by subtopic
- [`practice.md`](practice.md): exercises and interview prep
- [`projects.md`](projects.md): projects with prerequisites, plus Kaggle ideas
