# Pipeline Incident Copilot

An AI on-call engineer for data pipelines. It **detects** incidents in a live warehouse pipeline,
**triages** them, and **diagnoses the root cause** with an agent that is graded against a
benchmark of deliberately injected faults.

> Status: 🏗️ M0, repo foundation. Release 1 (`warehouse-mcp` on PyPI) targets 31 Jan 2027.

## How it works
1. **Live pipeline (GCP):** Wikipedia's edit stream → Pub/Sub → BigQuery → dbt, orchestrated hourly.
2. **Chaos with ground truth:** a fault injector breaks the pipeline in 8 labelled ways.
3. **Detection (ML):** forecasts what "normal" looks like and alerts on deviations.
4. **Diagnosis (agent, AWS):** a LangGraph agent walks lineage, runs guarded read-only SQL and
   reads runbooks, then reports a root cause with evidence; fixes need human approval.
5. **Evals:** every agent change is scored on accuracy, cost and latency.

See [docs/architecture.md](docs/architecture.md) and the ADRs in [docs/adr/](docs/adr/).

## Modules
| Module | Plan | Weeks | Mode | Purpose |
|---|---|---|---|---|
| [`packages/llm_core`](packages/llm_core/) | M1, M15 | W1–2, W15 | 📚 | Provider-agnostic LLM client, raw tool-calling loop, cost accounting; later routing and caching |
| [`packages/warehouse_mcp`](packages/warehouse_mcp/) | M6 | W4 | 📚 | Standalone MCP server: dbt lineage, run results, freshness and guarded read-only BigQuery SQL |
| [`packages/knowledge`](packages/knowledge/) | M7 | W5–6 | 📚 | RAG over runbooks and postmortems: chunking, hybrid BM25 + vector search, reranking, retrieval evals |
| [`packages/agent`](packages/agent/) | M8 | W7 | 📚 | LangGraph root-cause-analysis agent with budgets, human approval and resumable checkpoints |
| [`packages/evals`](packages/evals/) | M9 | W8–9 | 📚 | Benchmark of injected-fault incidents, LLM-as-judge with human calibration, significance testing |
| [`packages/detection`](packages/detection/) | M12 | W10–11 | 📚 | Classical ML: forecast expected metrics, anomaly scores, drift (PSI), triage model, alert grouping |
| [`packages/guardrails`](packages/guardrails/) | M14 | W14 | 📚 | Prompt-injection defences, tool permissioning and PII redaction |
| [`packages/api`](packages/api/) | M10 | W8 | — | FastAPI backend (REST + SSE) |
| [`pipeline/ingest`](pipeline/ingest/) | M2, M3 | W2–3 | 📚 | Resumable Wikimedia recentchange stream into Pub/Sub, plus the BigQuery sink |
| [`pipeline/dbt`](pipeline/dbt/) | M3 | W3 | 📚 | dbt project: staging and hourly marts over raw |
| [`pipeline/orchestration`](pipeline/orchestration/) | M4 | W3 | 📚 | Airflow (docker compose) hourly DAG: dbt build → table metrics → artifact upload |
| [`pipeline/metrics`](pipeline/metrics/) | M4 | W3 | 📚 | Table data-quality metrics (row count, freshness, null rates) into ops |
| [`pipeline/faults`](pipeline/faults/) | M5 | W3–4 | 📚 | Labelled fault injector: 8 fault types, each with a ground-truth label for evals |
| [`ui`](ui/) | M11 | W8, W13, W17 | 🤖 | Next |
| [`infra/gcp`](infra/gcp/) | M2→M17 | W2, W17 | — | Terraform for the GCP data plane: BigQuery datasets, Pub/Sub, IAM |
| [`infra/aws`](infra/aws/) | M17 | W17 | — | Terraform for the AWS AI plane: network, ECS Fargate, RDS pgvector, secrets, observability |

📚 = hand-built to learn · 🤖 = vibe-coded

## Quickstart
```bash
make setup   # needs only uv; it installs Python 3.15 and everything else
make check   # lint + mypy strict + tests
cp .env.example .env
```

## Repo layout
```
packages/   AI plane: llm_core · warehouse_mcp · knowledge · agent · evals · detection · guardrails · api
pipeline/   data plane: ingest · dbt · orchestration · metrics · faults
ml_lab/     learning notebooks (micrograd, tiny transformer)
ui/         Next.js demo UI
infra/      Terraform: gcp/ · aws/
docs/       architecture · adr/ · runbooks/ (RAG corpus) · templates/ · plan · roadmap
scripts/    repo tooling (changelog guard)
```

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md). License: [MIT](LICENSE).
