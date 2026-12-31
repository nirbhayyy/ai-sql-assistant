from langgraph.graph import StateGraph,START,MessagesState
from langgraph.prebuilt import ToolNode,tools_condition
from agent.llm import llm
from agent.mcp_client import get_mcp_tools
from agent.prompts import SYSTEM_PROMPT
from langchain_core.messages import SystemMessage
from agent.state import SQLAgentState
from agent.node import track_sql_execution


async def build_graph():
    tools= await get_mcp_tools()

    llm_with_tool=llm.bind_tools(tools)

    async def agent_node(state:MessagesState):
        messages=[
            SystemMessage(content=SYSTEM_PROMPT),
            *state['messages']
        ]
        res=await llm_with_tool.ainvoke(messages)

        return {'messages':[res]}

    builder=StateGraph(SQLAgentState)

    builder.add_node('agent',agent_node)
    builder.add_node('tools',ToolNode(tools))
    builder.add_node("track_sql_execution",track_sql_execution) 

    builder.add_edge(START,'agent')
    builder.add_conditional_edges('agent',
        tools_condition)

    builder.add_edge('tools','track_sql_execution')
    builder.add_edge('track_sql_execution','agent')
    return builder.compile()
