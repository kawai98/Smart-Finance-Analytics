from fastapi import FastAPI

app = FastAPI(title="Smart Finance Analytics")


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}
