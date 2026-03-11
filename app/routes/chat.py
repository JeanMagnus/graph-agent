from fastapi import APIRouter, Request
from app.schemas.chat import ChatInput, ChatOutput
from app.agent.graph import workflow
from app.core.config import settings
from langchain_core.messages import HumanMessage
from langgraph.checkpoint.postgres.aio import AsyncPostgresSaver

router = APIRouter()


# Rota para utilizar o agente
@router.post("/chat", response_model=ChatOutput)
async def chat_endpoint(request: ChatInput, req: Request):
    # Recuperando o grafo que já está pronto e conectado
    graph = req.app.state.graph # -> o app.state guarda o grafo enquanto o server estiver ligado
                                # e o req da Request pede para acessar esse grafo guardado
    
    config = {"configurable": {"thread_id": request.thread_id}}
    inputs = {"messages": [HumanMessage(content=request.message)]}
    
    result = await graph.ainvoke(inputs, config)
    last_msg = result["messages"][-1].content

    return ChatOutput(response=last_msg, thread_id=request.thread_id)