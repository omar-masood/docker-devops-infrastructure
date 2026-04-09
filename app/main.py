from fastapi import FastAPI, HTTPException
import os
import datetime

app = FastAPI(title="Docker DevOps Infrastructure API")

@app.get("/")
def read_root():
    return {
        "message": "Welcome to the Docker DevOps Infrastructure API. This interface serves as the foundation for our containerized DevOps environment.",
        "version": "1.0",
        "container_time": datetime.datetime.now().isoformat()
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/env")
def get_env():
    # Demonstrating how environment variables are passed to the container
    return {
        "APP_ENVIRONMENT": os.getenv("APP_ENVIRONMENT", "Not Set"),
        "DB_HOST": os.getenv("DB_HOST", "localhost"),
        "USER_NAME": os.getenv("USER_NAME", "Anonymous")
    }

@app.get("/write")
def write_data(data: str = "Hello from Docker!"):
    # Demonstrating persistence with Volumes and Bind Mounts
    try:
        path = "/data/notes.txt"
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "a") as f:
            f.write(f"{datetime.datetime.now()}: {data}\n")
        return {"status": "success", "message": f"Wrote to {path}"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/read")
def read_data():
    # Demonstrating reading from Volumes and Bind Mounts
    try:
        path = "/data/notes.txt"
        if not os.path.exists(path):
            return {"status": "error", "message": "File not found. Try writing first!"}
        with open(path, "r") as f:
            lines = f.readlines()
        return {"status": "success", "data": lines[-10:]} # Return last 10 lines
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
