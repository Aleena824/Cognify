from fastapi import FastAPI

app = FastAPI(title="Cognify")

@app.get("/health")
def health():
    return {"status":"ok"}
