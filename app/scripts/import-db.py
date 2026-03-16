import pandas as pd
import os
from sqlalchemy import create_engine


URI_DATABASE = os.getenv("URI_DATABASE")
TABLE_NAME = "mental"


# IMPORTANDO A TABELA DO CONTEUDO .CSV PARA O BANCO DE DADOS POSTGREE 
df = pd.read_csv('docs/survey.csv')
engine = create_engine(URI_DATABASE)
df.to_sql(TABLE_NAME, engine, if_exists='replace', index=False)

# PARA IMPORTAR O CSV DIRETO NO CONTAINER DO DOCKER É PRECISO PRIMEIRO SUBIR ELE COM O DOCKER COMPOSE
# E UTILIZAR O COMANDO NO TERMINAL EXTERNO: docker compose exec api uv run python -m app.scripts.import-db


