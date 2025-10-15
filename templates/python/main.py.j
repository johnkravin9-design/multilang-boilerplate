from fastapi import FastAPI
from pydantic import BaseModel
import os

app = FastAPI(title="{{ project_name }} API", version="1.0.0")

class HealthCheck(BaseModel):
    status: str = "healthy"
    service: str = "{{ project_name }}"

@app.get("/")
def read_root():
    return {"message": "Welcome to {{ project_name }} Multi-Language Monorepo!"}

@app.get("/health")
def health_check():
    return HealthCheck()

@app.get("/{{ backend }}")
def backend_info():
    return {
        "framework": "{{ backend }}",
        "language": "Python",
        "project": "{{ project_name }}"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
