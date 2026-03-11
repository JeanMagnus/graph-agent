from pydantic import BaseModel

# Classe para receber o input a partir da mensagem 
class ChatInput(BaseModel):
    message: str
    thread_id: str = "default"

# Classe para retornar a resposta do modelo
class ChatOutput(BaseModel):
    response: str
    thread_id: str