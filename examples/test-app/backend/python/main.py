from fastapi import FastAPI
app = FastAPI(title="test-app API")

@app.get("/")
def read_root():
    return {"message": "Hello from test-app Python service!"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)