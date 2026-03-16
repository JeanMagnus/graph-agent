from langchain_community.agent_toolkits import SQLDatabaseToolkit
from langgraph.prebuilt import ToolNode
from app.core.config import db_mental, model, db_bussola


toolkit = SQLDatabaseToolkit(db=db_bussola, llm=model)

tools = toolkit.get_tools()
tool_node = ToolNode(tools=tools)
