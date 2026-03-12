from fastapi import APIRouter, Request, BackgroundTasks
from app.schemas.chat import ChatInput, ChatOutput
from app.agent.graph import workflow
from app.core.config import settings
from langchain_core.messages import HumanMessage
from langgraph.checkpoint.postgres.aio import AsyncPostgresSaver
from app.core.persistance import sync_checkpoints

router = APIRouter()


# Rota para utilizar o agente
@router.post("/chat", response_model=ChatOutput)
async def chat_endpoint(request: ChatInput, req: Request, background_tasks: BackgroundTasks): # Adicionei aqui o background para add o check no postgres tbm
    # Recuperando o grafo que já está pronto e conectado
    graph = req.app.state.graph # -> o app.state guarda o grafo enquanto o server estiver ligado
                                # e o req da Request pede para acessar esse grafo guardad
        
    redis_cp = req.app.state.redis_checkpointer
    pg_cp = req.app.state.pg_checkpointer
    
    config = {"configurable": {"thread_id": request.thread_id}}

    state = await redis_cp.aget(config)

    if not state:
        print(f"Thread{request.thread_id} nao encontrada! ")
        pg_state_tuple = await pg_cp.aget_tuple(config)

        if pg_state_tuple:
             
             restore_config = {
                  "configurable": {
                       "thread_id": request.thread_id,
                       "checkpoint_ns": pg_state_tuple.config["configurable"].get("checkpoint_ns", "")
                  }
             }

             await redis_cp.aput(
                restore_config, 
                pg_state_tuple.checkpoint, 
                pg_state_tuple.metadata,
                pg_state_tuple.pending_writes
             )

    inputs = {"messages": [HumanMessage(content=request.message)]} 
    result = await graph.ainvoke(inputs, config)
    last_msg = result["messages"][-1].content

    checkpoint_state = await redis_cp.aget_tuple(config)

    if checkpoint_state:
          background_tasks.add_task(
               sync_checkpoints, 
               request.thread_id, 
               checkpoint_state.checkpoint, 
               checkpoint_state.metadata,
               checkpoint_state.pending_writes,
               checkpoint_state.config["configurable"].get("checkpoint_ns", "")
            )  

    return ChatOutput(response=last_msg, thread_id=request.thread_id)