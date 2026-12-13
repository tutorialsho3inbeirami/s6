"""in this file we will create a simple FastAPI application."""
from fastapi import FastAPI
import uvicorn

app = FastAPI()

@app.get("/")
def index():
    """this function will return a welcome message."""
    return {"message": "Hello, World!"}



if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=False)
