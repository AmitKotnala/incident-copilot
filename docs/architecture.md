# Architecture

```mermaid
flowchart LR
  subgraph GCP["Data plane · GCP asia-south1"]
    W[Wikimedia SSE stream] --> I[pipeline/ingest] --> PS[(Pub/Sub)] --> BQ[(BigQuery raw)]
    BQ --> DBT[pipeline/dbt] --> AN[(analytics marts)]
    AF[pipeline/orchestration<br/>Airflow hourly] --> DBT
    AF --> M[pipeline/metrics] --> OPS[(ops.table_metrics)]
    F[pipeline/faults] -. injects + labels .-> I
    F --> LBL[(ops.incident_labels)]
  end
  subgraph AWS["AI plane · AWS ap-south-1"]
    D[detection] --> AG[agent]
    AG --> MCP[warehouse_mcp]
    AG --> K[knowledge<br/>pgvector]
    AG --> LLM[llm_core<br/>Claude / Bedrock]
    G[guardrails] -.-> AG
    E[evals] --> AG
    API[api · FastAPI + SSE] --> AG
  end
  MCP --> BQ
  MCP --> ART[(dbt artifacts on GCS)]
  UI[ui · Next.js] --> API
  LBL --> E
```

_Filled in properly as modules land. Each module's README holds its own detail._
