from typing import TypedDict,Literal
from langgraph.graph import StateGraph,START,END
from pydantic import BaseModel
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

class Person(BaseModel):
    name : str
    age : int
    city : str

llm = ChatGroq(model="openai/gpt-oss-20b",temperature=0.1)
structure_llm = llm.with_structured_output(Person)
result = structure_llm.invoke("Ravi is 30 years old and lives in Pune")
print(result)
print(result.name)

