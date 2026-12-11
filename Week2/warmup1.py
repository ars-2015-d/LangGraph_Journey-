from typing import TypedDict
from langgraph.graph import StateGraph,START,END
from dotenv import load_dotenv

load_dotenv()

class week2(TypedDict):
    count : int

def add_node(state):
    node = state["count"]+1
    return {"count":node}

builder = StateGraph(week2)

builder.add_node("added",add_node)

builder.add_edge(START,"added")
builder.add_edge("added",END)

app = builder.compile()

result = app.invoke({"count":2})

print(result)