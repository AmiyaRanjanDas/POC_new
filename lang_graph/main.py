# pip install -U langgraph langchain-core langchain-openai

from typing import TypedDict, Optional
from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from llm_client import get_llm

# ---------- 1. Define the shared state ----------
class State(TypedDict):
    user_query: Optional[str]
    intent: Optional[str]
    result: Optional[str]


# ---------- 2. Initialize model ----------
llm = get_llm()


# ---------- 3. Intent classification node ----------
intent_prompt = ChatPromptTemplate.from_template("""
You are an intent classification assistant.
Classify the user query into one of: [math, code].
Return ONLY the intent name.
Query: {user_query}
""")

def classify_intent_node(state: State) -> State:
    query = state["user_query"]
    if not query:
        return state
    response = llm.invoke(intent_prompt.format_prompt(user_query=query))
    intent = response.content.strip().lower()
    print(f"🧭 Detected intent: {intent}")
    return {"intent": intent}


# ---------- 4. Math agent ----------
def math_agent_node(state: State) -> State:
    if state.get("intent") != "math":
        return state
    try:
        result = eval(state["user_query"])
        return {"result": f"🧮 Math Result: {result}"}
    except Exception as e:
        return {"result": f"⚠️ Math Error: {e}"}


# ---------- 5. Code agent ----------
def code_agent_node(state: State) -> State:
    if state.get("intent") != "code":
        return state
    code = f"""# Example code snippet for: {state['user_query']}
def {state['user_query'].replace(' ', '_')}():
    pass
"""
    return {"result": code}


# ---------- 6. Routing function ----------
def route_intent(state: State):
    intent = state.get("intent")
    if intent == "math":
        return "math"
    elif intent == "code":
        return "code"
    else:
        return "unknown"


# ---------- 7. Build the graph ----------
graph = StateGraph(State)

graph.add_node("classify_intent", classify_intent_node)
graph.add_node("math_agent", math_agent_node)
graph.add_node("code_agent", code_agent_node)

graph.add_edge(START, "classify_intent")
graph.add_conditional_edges(
    "classify_intent",
    route_intent,
    {
        "math": "math_agent",
        "code": "code_agent",
        "unknown": END
    }
)
graph.add_edge("math_agent", END)
graph.add_edge("code_agent", END)

# ✅ COMPILE THE GRAPH (important new step!)
app = graph.compile()


# ---------- 8. Run the graph ----------
def run_graph(query: str):
    initial_state = {"user_query": query, "intent": None, "result": None}
    final_state = app.invoke(initial_state)
    return final_state.get("result")


# ---------- 9. Demo ----------
for q in ["12 * (3 + 5)", "Write a function that reverses a string", "Hello"]:
    print("\n👤 User:", q)
    print("🤖 Response:", run_graph(q))
