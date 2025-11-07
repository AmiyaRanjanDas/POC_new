# main.py
from fastapi import FastAPI
from models.schema import ChatRequest, ChatResponse
from orchestrator.orchestrator import Orchestrator
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="AI Procurement Assistant MVP")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # restrict later
    allow_methods=["*"],
    allow_headers=["*"],
)

orchestrator = Orchestrator()

@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    intent, agent, reply = orchestrator.handle_message(request.message)
    return ChatResponse(
        response=reply,
        intent=intent,
        agent_used=agent
    )
