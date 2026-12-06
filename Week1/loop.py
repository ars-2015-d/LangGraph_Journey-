from typing import TypedDict
from langgraph.graph import StateGraph,START,END
from dotenv import load_dotenv

load_dotenv()

class loops(TypedDict):
    count : int


def add_node(state):
    return {"count" : state["count"]+1}

def router(state):
    if state["count"] < 5:
        return "add"
    else:
        return END


builder = StateGraph(loops)

builder.add_node("add",add_node)

builder.add_edge(START,"add")

builder.add_conditional_edges("add",router)
builder.add_edge("add",END)

app = builder.compile()

print(app.invoke({"count": 0}))