import asyncio

from langchain_ollama import ChatOllama
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent


async def main():

    client = MultiServerMCPClient(
        {
            "local-files": {
                "transport": "stdio",
                "command": "python",
                "args": [
                    r"C:\Python\McpLangchain\server.py"
                ]
            }
        }
    )

    tools = await client.get_tools()

    print("Available MCP tools:")

    for tool in tools:
        print("-", tool.name)

    llm = ChatOllama(
        model="qwen2.5:0.5b-instruct",
        temperature=0
    )

    agent = create_agent(
        llm,
        tools
    )

    result = await agent.ainvoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": (
                        "Find all documents that contain information "
                        "about validation and summarize the validation rules."
                    )
                }
            ]
        }
    )

    print("\n===== RESULT =====\n")

    print(
        result["messages"][-1].content
    )


if __name__ == "__main__":
    asyncio.run(main())