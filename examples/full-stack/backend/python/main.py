from fastapi import FastAPI
app = FastAPI(title="full-stack API")

@app.get("/")
def read_root():
    return {"message": "Hello from full-stack Python service!"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)