import os
from dotenv import load_dotenv
from google import genai
from text_chunker import chunks

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

response = client.models.embed_content(
    model="gemini-embedding-001",
    contents=chunks,
    config={"task_type": "RETRIEVAL_DOCUMENT"}
)

embeddings = [
    item.values for item in response.embeddings
]

print("\nTotal chunks:", len(chunks))

print("Total embeddings generated:", len(embeddings))

print("Dimensions per embedding:", len(embeddings[0]))

print("First 10 values:", embeddings[0][:10])