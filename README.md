# FormularyOps

A self-service platform that deploys and monitors a market access analytics product.

- **Platform:** service catalogue, asset inventory, audit log, GitOps deployment, observability.
- **Product:** Medicare Part D formulary pipeline, deal scenario comparison, contract term extraction, AI assistant with sources.

This is a personal learning project. It uses only public CMS data and synthetic contracts.

**Status:** step 1 of 16. A small API and a Postgres database run in Docker Compose. See the [roadmap](docs/ROADMAP.md) for what is built and what is planned.

## Run it

You need Docker with Compose. The commands are for PowerShell.

```powershell
Copy-Item .env.example .env   # then set your own password in .env
docker compose up -d --build
```

| URL | Purpose |
|---|---|
| http://127.0.0.1:8000/health | The API process is running |
| http://127.0.0.1:8000/ready | The API can reach the database (503 if it cannot) |
| http://127.0.0.1:8000/docs | Generated API docs |

`docker compose down` stops everything and keeps the data. Adding `-v` also deletes the data.

## Run the tests

You need Python 3.13. The tests do not need Docker or a database.

```powershell
cd api
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements-dev.txt
.venv\Scripts\python -m pytest
```
