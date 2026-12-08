from typing import TypedDict
from langgraph.graph import START,END,StateGraph
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()


class writer_checker(TypedDict):
    draft : str
    verdict : str
    tries : int

def writer(state):
    new_tries = state["tries"] + 1
    return {"tries": new_tries, "draft": f"draft number {new_tries}"}


def checker(state):
    read2 = state["tries"]
    if read2 >= 3:
        return {"verdict" : "approved"}
    else:
        return {"verdict" : "revise"}

def router(state):
    if state["verdict"] == "approved":
        return END
    else:
        return "write"

graph = StateGraph(writer_checker)

graph.add_node("write",writer)
graph.add_node("check",checker)

graph.add_edge(START,"write")
graph.add_edge("write","check")

graph.add_conditional_edges("check",router)

app = graph.compile()
result = app.invoke({"tries" : 0})
print(result)