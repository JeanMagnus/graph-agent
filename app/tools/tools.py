from langchain_community.agent_toolkits import SQLDatabaseToolkit
from langgraph.prebuilt import ToolNode
from app.core.config import db, model


toolkit = SQLDatabaseToolkit(db=db, llm=model)

tools = toolkit.get_tools()
tool_node = ToolNode(tools=tools)