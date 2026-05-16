from fastapi import FastAPI
from pydantic import BaseModel
from app.rag import ask_ai

app = FastAPI()

class ChatRequest(BaseModel):
    question: str

@app.get("/")
def home():
    return {
        "message": "Local AI Server Running"
    }

@app.post("/chat")
def chat(request: ChatRequest):

    response = ask_ai(request.question)

    return {
        "question": request.question,
        "response": response
    }