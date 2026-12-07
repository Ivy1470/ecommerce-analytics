from fastapi import FastAPI

app = FastAPI(title="E-commerce Analytics API")


@app.get("/")
def root() -> dict[str, str]:
    return {"message": "E-commerce Analytics API"}


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}