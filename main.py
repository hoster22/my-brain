from fastapi import FastAPI
from pydantic import BaseModel
import requests

app = FastAPI()

# Input format
class Query(BaseModel):
    query: str

@app.get("/")
def home():
    return {"message": "Brain is alive!"}

@app.post("/ask")
def ask(q: Query):
    # For now: just echo
    return {"reply": f"You asked: {q.query}"}
