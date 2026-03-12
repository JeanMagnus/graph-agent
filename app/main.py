from fastapi import FastAPI
from contextlib import asynccontextmanager
from langgraph.checkpoint.postgres.aio import AsyncPostgresSaver
from app.core.config import settings
from app.agent.graph import workflow
from app.routes import chat
from langgraph.checkpoint.redis import AsyncRedisSaver

# Organizador de checkpoints para guardar o grafo já pronto
# checkpoint_manager = {}   # ->> Não usei mais pois da pra guardar o grafo no estado do app

# @asynccontextmanager
# async def lifespan(app: FastAPI):
#     # Abrindo a conexak com o banco pela biblioteca
#     async with AsyncPostgresSaver.from_conn_string(settings.URI_DATABASE_CHECKPOINT) as checkpointer:
#         # Deve ser feito o setup pois cria as tabelas no Postgre caso não existam
#         await checkpointer.setup()
#         #checkpoint_manager["saver"] = checkpointer
#         #checkpoint_manager["graph"] = workflow.compile(checkpointer=checkpointer)

#         # Construindo o grafo uma única vez e guardando ele no estado app.state
#         app.state.graph = workflow.compile(checkpointer=checkpointer)
#         yield

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with AsyncRedisSaver.from_conn_string(settings.REDIS_URL) as redis_cp:
        app.state.redis_checkpointer = redis_cp

        async with AsyncPostgresSaver.from_conn_string(settings.URI_DATABASE_CHECKPOINT) as pg_cp:
            await pg_cp.setup()
            app.state.pg_checkpointer = pg_cp
            # Construindo o grafo uma única vez e guardando ele no estado app.state
            app.state.graph = workflow.compile(checkpointer=redis_cp)
            yield

app = FastAPI(lifespan=lifespan)
app.include_router(chat.router, tags=["Chat"])

@app.get("/", tags=["Health"])
async def root():
    return {"status": "online", "message": "Agent API is running."}