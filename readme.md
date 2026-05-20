# LearnSphere AI Chatbot

A local AI-powered chatbot using **Ollama**, **Phi3**, **FastAPI**, **LangChain**, and **ChromaDB**.

## Features

- Works fully offline
- Uses custom training data
- Provides course recommendations
- Provides career guidance
- Uses lightweight AI models

---

## System Requirements

### Minimum
| Component | Requirement |
|-----------|-------------|
| RAM       | 8 GB        |
| GPU       | 2 GB        |
| Storage   | SSD         |
| Python    | 3.10+       |

### Recommended
| Component | Requirement |
|-----------|-------------|
| OS        | Linux / Ubuntu |
| RAM       | 16 GB       |

---

## Setup Instructions

### 1. Create Project Folder
```bash
mkdir chatbot
cd chatbot
```

### 2. Create Virtual Environment
**Linux / Mac**
```bash
python3 -m venv venv
source venv/bin/activate
```
**Windows**
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Upgrade pip
```bash
pip install --upgrade pip
```

### 4. Install Python Libraries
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

### 5. Install Ollama
Download and install from [ollama.com](https://ollama.com).

### 6. Verify Ollama Installation
```bash
ollama --version
```

### 7. Download Phi3 Model
```bash
ollama run phi3
```

### 8. Create Application Structure
```bash
mkdir app
mkdir app/data
mkdir app/chroma_db
```

### 9. Create Training Data File
Create `app/data/project_info.txt` with your training content.

### 10. Ingest Training Data
```bash
python app/ingest.py
```
**Expected output:**
```
Training completed.
```
This process:
- Reads training files
- Splits text into chunks
- Creates embeddings
- Stores vectors in ChromaDB

### 11. Start Ollama Model
```bash
ollama run phi3
```
Keep this terminal running.

### 12. Start FastAPI Server
```bash
uvicorn app.main:app --reload
```
**Expected output:**
```
Uvicorn running on http://127.0.0.1:8000
```

---

## Project Structure
```
chatbot/
├── app/
│   ├── chroma_db/         # Vector database storage
│   ├── data/              # Training data files
│   │   └── project_info.txt
│   ├── ingest.py          # Data ingestion script
│   ├── main.py            # FastAPI server
│   └── rag.py             # RAG pipeline
├── venv/                  # Virtual environment
├── example.js
└── Readme.md
```
