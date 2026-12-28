from langchain_chroma import Chroma
import os
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import DirectoryLoader, TextLoader

loader = DirectoryLoader(
    "knowledge_base",
    glob="*.txt",
    loader_cls=TextLoader,
    loader_kwargs={"encoding": "utf-8"}
)

documents = loader.load()

print("Total documents loaded:", len(documents))
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

chunks = text_splitter.split_documents(documents)

print("Total chunks created:", len(chunks))

print("\nFirst chunk:")
print(chunks[0].page_content)

print("\nSource:")
print(chunks[0].metadata)
load_dotenv()

embedding_model = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001",
    google_api_key=os.getenv("GEMINI_API_KEY")
)

vector_store = Chroma.from_documents(
    documents=chunks,
    embedding=embedding_model,
    collection_name="intellidesk_langchain",
    persist_directory="chroma_db",
    ids=[f"lc_chunk_{i+1}" for i in range(len(chunks))]
)

print("Total chunks stored:", len(vector_store.get()["ids"]))

