from langgraph.graph import StateGraph,START,END
from typing import TypedDict
from dotenv import load_dotenv

load_dotenv()

class edge_condition(TypedDict):
    number : int
    result : str  

def check_node(state):
    return {}

def even_node(state):
    num1 = state["number"]
    return {"result":"even"}

def odd_node(state):
    num2 = state["number"]
    return {"result":"odd"}

def router(state):
    if state["number"] % 2 == 0:
        return "even"
    else:
        return "odd"

builder = StateGraph(edge_condition)

builder.add_node("check",check_node)
builder.add_node("even",even_node)
builder.add_node("odd",odd_node)

builder.add_edge(START,"check")

builder.add_conditional_edges("check",router)
builder.add_edge("even", END)
builder.add_edge("odd", END)

app = builder.compile()
result = app.invoke({"number": 7})
print(result)