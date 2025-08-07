import asyncio
from typing import cast

from agents import Agent, Runner, Tool
from agents_arcade import get_arcade_tools
from arcadepy import AsyncArcade
from dotenv import load_dotenv

load_dotenv()


async def main():
    client = AsyncArcade()
    tools = cast(list[Tool], await get_arcade_tools(client, toolkits=["demo"]))
    lorem_agent = Agent(
        name="Lorem agent",
        instructions="You are a helpful assistant that can assist with lorem ipsum text generation.",
        model="gpt-4o-mini",
        tools=tools,
    )
    result = await Runner.run(
        starting_agent=lorem_agent,
        input="First 5 lorem ipsum words",
        context={"user_id": "anony@mou.se"},
    )
    print("Final output:\n", result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
