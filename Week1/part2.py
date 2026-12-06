from typing import TypedDict,Annotated
import operator
from langgraph.graph import StateGraph,START,END
from dotenv import load_dotenv

load_dotenv()

class state_reducer(TypedDict):
    notes : Annotated[list[str] , operator.add]


def first_notes(state):
    return{"notes":["one"]}

def second_notes(state):
    return{"notes":["two"]}

graph = StateGraph(state_reducer)

graph.add_node("notes1",first_notes)
graph.add_node("notes2",second_notes)

graph.add_edge(START,"notes1")
graph.add_edge("notes1","notes2")
graph.add_edge("notes2",END)

app2 = graph.compile()
result = app2.invoke({"notes":[]})
print(result)
