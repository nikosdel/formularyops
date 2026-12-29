# Roadmap

Each step is one branch, merged into `main` by pull request.

| Step | Branch | Result | Status |
|---|---|---|---|
| 1 | `step-01-api-docker` | FastAPI service and Postgres running in Docker Compose | Planned |
| 2 | `step-02-ci` | GitHub Actions runs linting, tests and an image build | Planned |
| 3 | `step-03-catalogue-audit` | Service catalogue, asset inventory and audit log API, with migrations | Planned |
| 4 | `step-04-web` | React website for the catalogue and inventory | Planned |
| 5 | `step-05-observability` | OpenTelemetry, Prometheus and a Grafana dashboard | Planned |
| 6 | `step-06-kubernetes` | Services running on a local kind cluster | Planned |
| 7 | `step-07-terraform` | Cluster and platform tools created by Terraform | Planned |
| 8 | `step-08-gitops` | Argo CD deploys environments requested in the catalogue | Planned |
| 9 | `step-09-pipeline` | Airflow loads CMS formulary files through SeaweedFS into Postgres | Planned |
| 10 | `step-10-dbt` | dbt models, data tests and reconciliation | Planned |
| 11 | `step-11-deal-analytics` | Rebate scenario comparison in Streamlit | Planned |
| 12 | `step-12-contract-reader` | Terms extracted from synthetic PDFs, with human approval | Planned |
| 13 | `step-13-ai-assistant` | Question answering with sources, and accuracy tests | Planned |
| 14 | `step-14-reliability` | SLOs, alerts, rollback, a failure test and a postmortem | Planned |
| 15 | `step-15-snowflake` | dbt models and Cortex AI on a Snowflake trial | Planned |
| 16 | `step-16-aws` | Small S3 deployment with Terraform and a budget alert | Planned |
