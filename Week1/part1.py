from typing import TypedDict
from langgraph.graph import StateGraph,START,END
from dotenv import load_dotenv

load_dotenv()

class State(TypedDict):
    name : str
    greeting : str

def greeting_node(state):
    wish = state["name"]
    return{"greeting": f"Happy birthday ra {wish}"}

graph = StateGraph(State)
graph.add_node("greet",greeting_node)

graph.add_edge(START,"greet")
graph.add_edge("greet",END)

app = graph.compile()
result = app.invoke({"name":"rohith"})
print(result)


