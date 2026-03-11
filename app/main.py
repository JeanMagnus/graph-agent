from fastapi import FastAPI
from contextlib import asynccontextmanager
from langgraph.checkpoint.postgres.aio import AsyncPostgresSaver
from app.core.config import settings
from app.agent.graph import workflow
from app.routes import chat

# Organizador de checkpoints para guardar o grafo já pronto
# checkpoint_manager = {}   # ->> não usei mais pois da pra guardar o grafo no estado do app

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with AsyncPostgresSaver.from_conn_string(settings.URI_DATABASE_CHECKPOINT) as checkpointer:
        # Deve ser feito o setup pois cria as tabelas no Postgre caso não existam
        await checkpointer.setup()
        #checkpoint_manager["saver"] = checkpointer
        #checkpoint_manager["graph"] = workflow.compile(checkpointer=checkpointer)

        # Construindo o grafo uma única vez e guardando ele no estado app.state
        app.state.graph = workflow.compile(checkpointer=checkpointer)
        yield

app = FastAPI(lifespan=lifespan)
app.include_router(chat.router, tags=["Chat"])

@app.get("/", tags=["Health"])
async def root():
    return {"status": "online", "message": "Agent API is running."}