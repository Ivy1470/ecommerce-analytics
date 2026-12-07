from fastapi import FastAPI

app = FastAPI(title="E-commerce Analytics API")


@app.get("/")
def root() -> dict[str, str]:
    return {"message": "E-commerce Analytics API"}


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}

from backend.products import router as products_router

app.include_router(products_router)
