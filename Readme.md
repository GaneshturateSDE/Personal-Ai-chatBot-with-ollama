# LearnSphere AI Chatbot Setup Guide

LearnSphere AI Chatbot is a local AI-powered chatbot using Ollama, Phi3, FastAPI, LangChain, and ChromaDB.

This chatbot:
- Works locally
- Uses your own training data
- Provides course recommendations
- Provides career guidance
- Uses lightweight AI models
- Supports offline usage

---

# System Requirements

Minimum:
- 8GB RAM
- 2GB GPU
- SSD storage
- Python 3.10+

Recommended:
- Linux or Ubuntu
- 16GB RAM

---

# Step 1 — Create Project Folder

```bash
mkdir chatbot
cd chatbot
```
Step 2 — Create Virtual Environment
Linux / Mac
```bash
python3 -m venv venv

source venv/bin/activate
```
Windows
```bash
python -m venv venv
venv\Scripts\activate
```
Step 3 — Upgrade pip
```bash
pip install --upgrade pip
```
Step 4 — Install Python Libraries
```bash
pip install fastapi uvicorn
pip install langchain
pip install langchain-community
pip install langchain-core
pip install langchain-text-splitters
pip install langchain-huggingface
pip install chromadb
pip install sentence-transformers
```
Step 5 — Install Ollama

Download and install Ollama:
```bash
https://ollama.com
```

Step 6 — Verify Ollama Installation
```bash
ollama --version
```
Step 7 — Download Phi3 Model
```bash
ollama run phi3
```

This downloads the lightweight Phi3 model locally.

Step 8 — Create Application Structure
```bash
mkdir app
mkdir app/data
mkdir app/chroma_db
```
Step 9 — Create Training Data File

Create file:
```bash
app/data/project_info.txt
```
```bash
python app/ingest.py
```
#Expected Output:

Training completed.

This process:

Reads training files
Splits text into chunks

Creates embeddings
Stores vectors in ChromaDB

Step 12 — Start Ollama Model
```bash
ollama run phi3
```
Keep terminal running.

Step 13 — Run FastAPI Server
```bash
uvicorn app.main:app --reload
```

#Expected Output:
```bash
Uvicorn running on http://127.0.0.1:8000
```



