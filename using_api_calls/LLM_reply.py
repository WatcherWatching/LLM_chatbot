import os 

from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.3,
)


result = llm.invoke("Who won FiFA World Cup in 2026?")

print(result.content)

