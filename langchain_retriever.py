
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma

load_dotenv()

embedding_model = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001",
    google_api_key=os.getenv("GEMINI_API_KEY")
)

vector_store = Chroma(
    collection_name="intellidesk_langchain",
    persist_directory="chroma_db",
    embedding_function=embedding_model
)

retriever = vector_store.as_retriever(
    search_kwargs={"k": 3}
)

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=os.getenv("GEMINI_API_KEY")
)

prompt = ChatPromptTemplate.from_template("""
You are IntelliDesk AI, an IT support assistant.

Answer using only the provided context.

If the question is unrelated to IT support, respond:
"I can only assist with IT support-related questions."

If information is insufficient for an IT question,
recommend contacting IT support.

Do not invent company policies.
Never ask for passwords or MFA codes.

Context:
{context}

Employee question:
{question}
""")

chain = prompt | llm | StrOutputParser()


def generate_answer(question):

    results = retriever.invoke(question)

    context = "\n\n".join(
        document.page_content for document in results
    )

    answer = chain.invoke({
        "context": context,
        "question": question
    })

    return answer


if __name__ == "__main__":

    question = input("Enter your IT question: ")

    answer = generate_answer(question)

    print("\nIntelliDesk AI Answer:")
    print(answer)
