from fastapi import FastAPI

app = FastAPI(
    title="VOID",
    description="A Multi-Model Deliberation Framework",
    version="1.0.0"
)


@app.get("/")
async def root():
    return {
        "message": "Welcome to VOID"
    }