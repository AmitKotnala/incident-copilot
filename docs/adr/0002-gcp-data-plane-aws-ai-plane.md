# 2. GCP for the data plane, AWS for the AI plane

- Status: accepted
- Date: 2026-12-20

## Context and problem statement
The project needs a streaming warehouse pipeline and a deployed agent service. Indian AI Engineer
postings ask for AWS (38%) more than GCP (27%), but BigQuery + dbt is where the author's data
engineering experience is deepest.

## Considered options
1. All GCP (BigQuery + Vertex AI + Cloud Run)
2. All AWS (Redshift/Athena + Bedrock + ECS)
3. **GCP data plane + AWS AI plane**

## Decision outcome
Option 3.
- **Data plane (GCP, `asia-south1`):** Wikimedia stream → Pub/Sub → BigQuery → dbt.
- **AI plane (AWS, `ap-south-1`):** ECS Fargate (api, agent), RDS Postgres 16 + pgvector, Bedrock.

The planes talk only through `warehouse-mcp` (read-only BigQuery, dbt artifacts on GCS) and the API.

### Consequences
- Good: shows both clouds on the CV; plays to existing BigQuery/dbt strength; mirrors real companies
  where the warehouse and the app platform live in different places.
- Bad: cross-cloud credentials (a GCP service account used from AWS) and egress. Mitigation: a
  least-privilege read-only BigQuery role, secrets in AWS Secrets Manager, and small query results
  (`max_rows` ≤ 1000, 1 GB scan cap).
