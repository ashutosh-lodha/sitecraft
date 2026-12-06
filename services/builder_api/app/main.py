from fastapi import FastAPI

app = FastAPI(title="Sitecraft builder-api")


@app.get("/healthz")
async def healthz() -> dict[str, str]:
    return {"status": "ok"}
