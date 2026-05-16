from fastapi import FastAPI
from pydantic import BaseModel
from app.rag import ask_ai

app = FastAPI()

class ChatRequest(BaseModel):
    question: str

class TrainRequest(BaseModel):
    text: str    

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

@app.post("/train")
def train_data(request: TrainRequest):

    file_path = "app/data/project_overview.txt"

    with open(file_path, "a", encoding="utf-8") as f:

        f.write(request.text + "\n")
        print(f"Added new training data: {request.text}")

    return {
        "message": "Training data added successfully"
    }