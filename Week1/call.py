from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature= 0.1
)

call = llm.invoke("Write a one-line trip plan for Goa")
print(call.content)