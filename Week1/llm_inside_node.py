from typing import TypedDict
from langgraph.graph import StateGraph,START,END
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature= 0.1
)

class Trip_planner(TypedDict):
    query : str
    draft : str
    feedback : str
    verdict : str
    tries : int

def writer(state):
    query = state["query"]
    feedback = state["feedback"]
    tries = state["tries"]

    prompt =f"you act as a professional trip planner and make a perfect plan for us using {query}"

    if feedback:
        prompt = prompt + "Fix these problems: " + feedback
    reply = llm.invoke(prompt)
    return {"draft": reply.content, "tries": tries + 1}

def checker(state):
    draft = state["draft"]
    tries = state["tries"]

    prompt = f"Judge this trip plan. Start your reply with ONE word: approved or revise. Then give a short reason. Plan: " + draft

    reply = llm.invoke(prompt)
    text = reply.content

    ###verdict = text.split()[0].strip(".,!").lower()

    verdict= text.split()
    if verdict:
        verdict = verdict[0].strip(".,!").lower()
    else:
        verdict = "retry"

    if verdict != "approved":
        verdict = "revise"

    if tries >= 3:
        verdict = "approved"

    return {"verdict": verdict, "feedback": text}
def router(state):
    if state["verdict"] == "approved":
        return END
    else:
        return "write"

graph = StateGraph(Trip_planner)

graph.add_node("write",writer)
graph.add_node("check",checker)

graph.add_edge(START,"write")
graph.add_edge("write","check")

graph.add_conditional_edges("check",router)

app = graph.compile()
result = app.invoke({"query":"plan 3 days plan to mumbai","tries":0,"feedback":"","draft":"","verdict":""})
print(result)