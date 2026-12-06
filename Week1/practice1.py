import operator
from langgraph.graph import StateGraph,START,END
from typing import TypedDict,Annotated
from dotenv import load_dotenv

load_dotenv()

class practice1_state(TypedDict):
    name : str
    greeting : str

def greeting(state):
    wish = state["name"]
    return {"greeting":f"How are you {wish}"}

graph = StateGraph(practice1_state)

graph.add_node("greet",greeting)

graph.add_edge(START,"greet")
graph.add_edge("greet",END)

app = graph.compile()
result = app.invoke({"name":"rohith"})
print(result)
