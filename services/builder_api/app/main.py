from fastapi import FastAPI

from app.core.config import get_settings

settings = get_settings()

app = FastAPI(
    title="Sitecraft builder-api",
    openapi_url=None if settings.environment == "prod" else "/openapi.json",
)


@app.get("/healthz")
async def healthz() -> dict[str, str]:
    return {"status": "ok"}
