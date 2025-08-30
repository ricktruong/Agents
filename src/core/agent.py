import asyncio
from datetime import datetime
from langchain_core.tools import tool
from langchain_mcp_adapters.tools import load_mcp_tools
from mcp import StdioServerParameters, ClientSession
from mcp.client.stdio import stdio_client
from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent

from src.common import settings

##### Configure MCP Server ######
server_params = StdioServerParameters(
    command='python',
    args=['src/core/mcp_server.py'],    # Path to MVP server script
    env=None # TODO: may need to set env
)

# Example for install the MCP server fetch tool: pip install mcp-server-fetch
# server_params = StdioServerParameters(
#     command='python',
#     args=['-m', 'mcp_server_fetch'],
#     env=None
# )

##### Local Tools ######
@tool # LangChain tool
def get_current_time() -> str:
    """Get the current date and time"""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

@tool
def calculate_percentage(value: float, percentage: float) -> float:
    """Calculate what percentage of a value is
    
    Args:
        value: the base value
        percentage: the percentage to calculate (e.g. 20 for 20%)
    """
    return (value * percentage) / 100

##### Main Agent Logic ######
async def run():
    # Start the MCP server as a subprocess
    async with stdio_client(server_params) as (read, write):
        # Establish a client session with the running server
        async with ClientSession(read, write) as session:
            await session.initialize()    # Finalize the connection and handshake
            
            """ MCP Tools """
            # MCP Server tools
            mcp_tools = await load_mcp_tools(session)
            print(f"MCP Tools: {[tool.name for tool in mcp_tools]}")
            
            # Local tools
            local_tools = [
                get_current_time,
                calculate_percentage,
            ]
            
            all_tools = mcp_tools + local_tools
            print(f"All Tools: {[tool.name for tool in all_tools]}")
            
            """ Agent Creation """
            # Configure the LLM
            llm = ChatOpenAI(model="gpt-4o-mini", temperature=0, api_key=settings.openai.api_key)
            
            # Create a ReAct agent (LangGraph) w/ the tools
            agent = create_react_agent(llm, all_tools)
            
            # Send a complex, multi-tool query to the agent
            response = await agent.ainvoke({
                'messages': [
                    {
                        'role': 'user',
                        'content': "What's the current time? Also calculate (3 + 5) * 12 and then find 15% of that result.",
                    }
                ]
            })

            # Print the agent's response
            print(f"Agent Response: {response['messages'][-1].content}")
            
##### Run the Agent ######
if __name__ == "__main__":
    asyncio.run(main())