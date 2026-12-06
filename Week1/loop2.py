from typing import TypedDict
from langgraph.graph import StateGraph,START,END
from dotenv import load_dotenv

load_dotenv()

class loop2(TypedDict):
    count : int

def add_one(state):
    return {"count" :state["count"]+1}

def router1(state):
    if state["count"] < 5:
        return "added"
    else:
        return END

graph1 = StateGraph(loop2)

graph1.add_node("added",add_one)

graph1.add_edge(START,"added")

graph1.add_conditional_edges("added",router1)
graph1.add_edge("added", END)

app = graph1.compile()

print(app.invoke({"count":0}))