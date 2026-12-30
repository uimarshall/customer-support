from fastapi import FastAPI

app = FastAPI(title="AI customer support Agent")


@app.get("/health")
def health() -> dict:
    return {"status": "ok, I'm working!!!"}