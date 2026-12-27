from fastapi import FastAPI
from uvicorn import run

from models import Article

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "alive"}

@app.get("/articles")


run(app, host="127.0.0.1", port=8000)
