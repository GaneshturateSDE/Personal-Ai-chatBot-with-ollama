from langchain_community.llms import Ollama

from langchain_community.vectorstores import Chroma

from langchain_huggingface import HuggingFaceEmbeddings

from langchain_text_splitters import CharacterTextSplitter

from langchain_core.documents import Document

embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

db = Chroma(
    persist_directory="app/chroma_db",
    embedding_function=embedding
)

llm = Ollama(model="phi3")

def ask_ai(question):

    results = db.similarity_search(question, k=2)

    context = "\n".join(
        [doc.page_content for doc in results]
    )

    prompt = f"""
You are LearnSphere AI assistant.

Rules:
- Give only 1 line answer.
- Keep answers short and simple.
- Answer like customer support assistant.
- Do not explain technical details.
- Use friendly language.

Context:
{context}

Question:
{question}
"""

    response = llm.invoke(prompt)

    return response