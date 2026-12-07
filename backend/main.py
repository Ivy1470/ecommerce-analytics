
"""Initialize the E-commerce Analytics API."""

from fastapi import FastAPI

from backend.sales import router as sales_router


app: FastAPI = FastAPI(title="E-commerce Analytics API")

app.include_router(sales_router)


@app.get("/")
def root() -> dict[str, str]:
    """Return the API welcome message."""
    return {"message": "E-commerce Analytics API"}


@app.get("/health")
def health() -> dict[str, str]:
    """Return the API health status."""
    return {"status": "ok"}
