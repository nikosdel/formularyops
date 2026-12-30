from fastapi import FastAPI
from fastapi.responses import JSONResponse

from app import db

app = FastAPI(title="FormularyOps API")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "formularyops-api"}


@app.get("/ready")
def ready() -> JSONResponse:
    if db.is_available():
        return JSONResponse({"status": "ready"})
    return JSONResponse(
        {"status": "not ready", "database": "unavailable"}, status_code=503
    )
