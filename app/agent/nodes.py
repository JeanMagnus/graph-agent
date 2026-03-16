from app.core.config import model, db_bussola
from app.agent.state import AgentState
from app.agent.prompt import SYSTEM_PROMPT
from app.tools.tools import tools
from langgraph.graph import END

# A função do node deve ser assíncrona (async) e invocar de modo assíncrono (ainvoke) para registrar no banco de dados
async def agent(state: AgentState):
    prompt = SYSTEM_PROMPT
    model_with_tools = model.bind_tools(tools)
    # Substituindo .invoke por await .ainvoke -> método assincrono do invoke
    response = await model_with_tools.ainvoke([prompt] + state["messages"])
    return {"messages": [response]}

# Essa função fica assincrona msm pois ela só verifica o estado que está na memória, não espera nada externo
def should_continue(state: AgentState):
    last_msg = state["messages"][-1]
    if last_msg.tool_calls:
        return "go_tools"
    return END