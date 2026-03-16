import os
from dotenv import load_dotenv
from langchain_community.utilities import SQLDatabase
from langchain_openai import AzureChatOpenAI

load_dotenv()

class Settings:
    URI_DATABASE = os.getenv("URI_DATABASE")
    URI_DATABASE_CHECKPOINT = os.getenv("URI_DATABASE_CHECKPOINT")
    URI_DATABASE_BUSSOLA = os.getenv("URI_DATABASE_BUSSOLA")
    
    # Configurações Azure
    AZURE_OPENAI_API_VERSION = os.getenv("AZURE_OPENAI_API_VERSION")
    AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
    AZURE_OPENAI_API_KEY = os.getenv("AZURE_OPENAI_API_KEY")
    AZURE_OPENAI_DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT")
    REDIS_URL = os.getenv("REDIS_URL")

settings = Settings()

# Inicialização do banco de ferramentas do agente sql
db_mental = SQLDatabase.from_uri(settings.URI_DATABASE)
db_bussola = SQLDatabase.from_uri(settings.URI_DATABASE_BUSSOLA)


model = AzureChatOpenAI(
    model="gpt-5-nano",
    azure_deployment=settings.AZURE_OPENAI_DEPLOYMENT,
    api_version=settings.AZURE_OPENAI_API_VERSION,
    azure_endpoint=settings.AZURE_OPENAI_ENDPOINT,
    api_key=settings.AZURE_OPENAI_API_KEY,
    temperature=0.7,
)