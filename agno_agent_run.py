import os
import asyncio
from agno.agent import Agent
from agno.db.sqlite import SqliteDb
from agno.models.openai import OpenAIChat
from agno.tools.mcp import MCPTools
from agno.utils.pprint import pprint_run_response
from dotenv import load_dotenv

load_dotenv()

model = OpenAIChat(
    api_key=os.getenv("COMET_API_KEY"),
    base_url="https://api.cometapi.com/v1",
)


async def main():
    # Create and connect MCPTools
    mcp_tools = MCPTools(transport="streamable-http", url="https://docs.agno.com/mcp")
    await mcp_tools.connect()

    try:
        # Create the Agent
        agno_agent = Agent(
            name="Agno Agent",
            model=model,
            db=SqliteDb(db_file="agno.db"),
            tools=[mcp_tools],
            add_history_to_context=True,
            markdown=True,
            debug_mode=True
        )

        response = await agno_agent.arun("what is agno?")
        pprint_run_response(response, markdown=True)

    finally:
        await mcp_tools.close()


# Run the async function
asyncio.run(main())