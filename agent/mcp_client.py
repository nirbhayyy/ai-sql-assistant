from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio
client=MultiServerMCPClient({
    'sql_assistant':{
        'transport':'streamable_http',
        'url':'http://127.0.0.1:8000/mcp'
    }
})

async def get_mcp_tools():
    tools=await client.get_tools()
    return tools



