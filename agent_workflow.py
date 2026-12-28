from ticket_manager import create_support_ticket
from langchain_retriever import generate_answer
import os
from typing import TypedDict
from dotenv import load_dotenv
from langgraph.graph import StateGraph, START, END
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=os.getenv("GEMINI_API_KEY")
)


# Define State
class AgentState(TypedDict):
    question: str
    request_type: str
    answer: str


# Classification Node
def classify_request(state: AgentState):

    prompt = f"""
    Classify the employee's request into one category:

    it_question: Asking for IT-related information.
    ticket_request: Asking to create an IT support ticket.
    unrelated: Not related to IT support.

    Return only the category name.

    Employee request: {state["question"]}
    """

    response = llm.invoke(prompt)

    request_type = response.text.strip().lower()

    if request_type not in [
        "it_question",
        "ticket_request",
        "unrelated"
    ]:
        request_type = "unknown"

    return {"request_type": request_type}
def search_documents(state: AgentState):
    return {
        "answer": generate_answer(state["question"])
    }


def create_ticket(state: AgentState):

    ticket = create_support_ticket(state["question"])

    return {
        "answer": (
            f"IT support ticket created successfully.\n"
            f"Ticket ID: {ticket['ticket_id']}\n"
            f"Status: {ticket['status']}"
        )
    }


def reject_request(state: AgentState):
    return {
        "answer": "I can only assist with IT support-related questions."
    }
def route_request(state: AgentState):
    return state["request_type"]



# Create Graph
workflow = StateGraph(AgentState)

# Register Nodes
workflow.add_node("classify_request", classify_request)
workflow.add_node("search_documents", search_documents)
workflow.add_node("create_ticket", create_ticket)
workflow.add_node("reject_request", reject_request)

# Starting Point
workflow.add_edge(START, "classify_request")

# Conditional Routing
workflow.add_conditional_edges(
    "classify_request",
    route_request,
    {
        "it_question": "search_documents",
        "ticket_request": "create_ticket",
        "unrelated": "reject_request"
    }
)

# Ending Points
workflow.add_edge("search_documents", END)
workflow.add_edge("create_ticket", END)
workflow.add_edge("reject_request", END)

# Compile Graph
app = workflow.compile()

# Execute Graph
question = input("Enter your IT question: ")

result = app.invoke({"question": question})

print("Request type:", result["request_type"])
print("IntelliDesk AI Answer:", result["answer"])