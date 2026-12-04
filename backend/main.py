from fastapi import FastAPI

app = FastAPI(title="E-commerce Analytics API")


@app.get("/")
def root():
    return {"message": "E-commerce Analytics API"}


@app.get("/health")
def health():
    return {"status": "ok"}
