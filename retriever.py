import os
import chromadb
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

db_client = chromadb.PersistentClient(path="chroma_db")

collection = db_client.get_collection(
    name="intellidesk_knowledge",
    embedding_function=None
)

question = input("Enter your IT question: ")

response = client.models.embed_content(
    model="gemini-embedding-001",
    contents=question,
    config={"task_type": "RETRIEVAL_QUERY"}
)

query_embedding = response.embeddings[0].values

results = collection.query(
    query_embeddings=[query_embedding],
    n_results=3
)


context = "\n\n".join(results["documents"][0])

prompt = f"""
You are IntelliDesk AI, an IT support assistant.

Answer the employee's question using only the
provided company knowledge base context.

Answer only IT support-related questions.

If the question is unrelated to IT support, respond:
"I can only assist with IT support-related questions."

If the question is IT-related but the context does not
contain enough information, recommend contacting IT support.

Do not invent company policies or procedures.

Never ask for passwords or MFA codes.

Context:
{context}

Employee question:
{question}
"""

answer = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt
)

print("\nIntelliDesk AI Answer:")
print(answer.text)