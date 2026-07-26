import os 
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm=ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.3
)

def chatbot_reply(message:str) -> str:
    """
    send one user message to the LLM and return its response 
    No previous conversation is sent to the model.
    therefore , the chatbot has no memory.
    """

    result = llm.invoke(message)

    return result.content

print("="*50)
print("Simple Groq Chatbot")
print("Type 'exit' to stop.")
print("=" * 50)

while True:
    user_message=input("\nYou: ").strip()

    if not user_message:
        continue

    if user_message.lower()=="exit":
        print("AI:Goodbye!")
        break

    try:
        response=chatbot_reply(user_message)

        print("\nBot:",response)

    except Exception as error:
        print("\nError",error)