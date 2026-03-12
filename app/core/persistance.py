from langgraph.checkpoint.postgres import PostgresSaver
from psycopg import connect
from app.core.config import settings


def sync_checkpoints(thread_id: str, checkpoint: dict, metadata: dict, pending_writes: list, checkpoint_ns: str = ""):
    with connect(settings.URI_DATABASE_CHECKPOINT, autocommit=True) as conn:
        checkpointer = PostgresSaver(conn)
        
        # 'new_versions' tenta rodar .items() em uma lista.
        # Vamos converter a lista de pending_writes em um dicionário de versões.
        # Geralmente: {write_id: version}
        versions_dict = {}
        if pending_writes:
            for w in pending_writes:
                # w costuma ser uma tupla (client_id, query, ...) ou objeto com ID
                if isinstance(w, (list, tuple)) and len(w) > 0:
                    versions_dict[str(w[0])] = "1" # Versão inicial
        
        checkpointer.put(
            config={
                "configurable": {
                    "thread_id": thread_id,
                    "checkpoint_ns": checkpoint_ns
                }
            },
            checkpoint=checkpoint,
            metadata=metadata,
            new_versions=versions_dict # Agora é um dicionário, o .items() vai funcionar!
        )
        print(f"Backup da Thread {thread_id} sincronizada.")