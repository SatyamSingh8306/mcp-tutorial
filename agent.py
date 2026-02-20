from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-120b"
)


from langchain_mcp_adapters.client import MultiServerMCPClient

client = MultiServerMCPClient(
    {
        "local-operation": {
                "transport": "http",  # HTTP-based remote server
                # Ensure you start your weather server on port 8000
                "url": "http://localhost:8000/mcp",
            }
    }
)

async def get_agent():
    tools = await client.get_tools()

    from langchain.agents import create_agent

    agent = create_agent(
        model=llm,
        tools=tools,
        system_prompt=""""You are a helpful assistant that can perform various operations using the tools provided. Use the tools to answer user queries effectively.""",

    )
    return agent

from langchain_core.messages import HumanMessage

if __name__ == "__main__":
    import asyncio
    agent = asyncio.run(get_agent())
    user_input = HumanMessage(content="open sad song music on youtube over chrome")
    response = asyncio.run(agent.ainvoke({"messages": [user_input]}))
    print("User Query : "  + user_input.content)
    print("Ai Answer" ,response["messages"][-1].content)
    
