from fastapi import FastAPI
from prometheus_fastapi_instrumentator import Instrumentator

app = FastAPI(title="devops-demo")

# Exposes Prometheus metrics at /metrics (used later by Grafana)
Instrumentator().instrument(app).expose(app)


@app.get("/")
def root():
    return {"message": "Hello from the DevOps project to mr mayur"}


@app.get("/health")
def health():
    return {"status": "ok"}
