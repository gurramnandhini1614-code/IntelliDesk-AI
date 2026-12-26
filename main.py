
import os
from dotenv import load_dotenv
from google import genai

# Read the API key from the .env file
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

# Check whether the API key is available
if not api_key:
    raise ValueError("Gemini API key is missing")

# Create a Gemini client
client = genai.Client(api_key=api_key)

print("Welcome to IntelliDesk AI!")
print("Gemini client created successfully.")

# Employee's IT support question
question = input("Enter your IT support question: ")

# Send the question to Gemini with IT support instructions
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=question,
    config={
        "system_instruction": """
        You are IntelliDesk AI, an enterprise IT support assistant.

        Your responsibilities are:
        1. Help employees resolve IT-related problems.
        2. Provide clear, step-by-step solutions.
        3. Use simple and professional language.
        4. Answer only IT support-related questions.
        5. If the issue cannot be resolved, recommend contacting IT support.
        6. Never ask for passwords or confidential information.
        7. Do not invent company policies or procedures.
        """
    }
)

# Display the question and AI answer
print("\nEmployee Question:")
print(question)

print("\nIntelliDesk AI Answer:")
print(response.text)

