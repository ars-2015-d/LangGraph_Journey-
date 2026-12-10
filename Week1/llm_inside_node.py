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

    prompt =f"You are a professional trip planner.Make a plan for: {query}Do not ask me any questions. Make your own assumptions.Write Day 1, Day 2, Day 3, with a time for each activity.Under 250 words. Costs in rupees."

    if feedback:
        prompt = prompt + "Fix these problems: " + feedback
    reply = llm.invoke(prompt)
    return {"draft": reply.content, "tries": tries + 1}

def checker(state):
    draft = state["draft"]
    tries = state["tries"]
    query = state["query"]

    prompt = f"You are a senior travel reviewer. The traveller asked: {query}. Judge this trip plan: {draft}. Say revise if the plan asks questions, if the total is over the budget, if the totals do not add up, or if a day has no times. Start your reply with ONE word: approved or revise. Then give a short reason under 40 words."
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
result = app.invoke({"query": "plan 3 days plan to mumbai, budget 15000 rupees","tries":0,"feedback":"","draft":"","verdict":""})
print(result)