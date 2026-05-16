import os


from langchain_core.documents import Document

from langchain_text_splitters import CharacterTextSplitter

from langchain_community.vectorstores import Chroma

from langchain_huggingface import HuggingFaceEmbeddings

from langchain_community.llms import Ollama

DATA_PATH = "app/data"

documents = []

# Read all txt files
for file_name in os.listdir(DATA_PATH):

    if file_name.endswith(".txt"):

        file_path = os.path.join(DATA_PATH, file_name)

        with open(file_path, "r") as f:

            text = f.read()

            doc = Document(
                page_content=text,
                metadata={"source": file_name}
            )

            documents.append(doc)

# Split documents
splitter = CharacterTextSplitter(
    chunk_size=300,
    chunk_overlap=30
)

docs = splitter.split_documents(documents)

# Embedding model
embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Store into ChromaDB
db = Chroma.from_documents(
    docs, 
    embedding,
    persist_directory="app/chroma_db"
)

db.persist()

print("All files trained successfully.")