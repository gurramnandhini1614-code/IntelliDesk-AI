import chromadb
from text_chunker import chunks
from embedding_generator import embeddings

client = chromadb.PersistentClient(path="chroma_db")

collection = client.get_or_create_collection(
    name="intellidesk_knowledge",
    embedding_function=None
)

ids = [f"chunk_{i+1}" for i in range(len(chunks))]

collection.upsert(
    ids=ids,
    documents=chunks,
    embeddings=embeddings
)

print("Total chunks stored:", collection.count())