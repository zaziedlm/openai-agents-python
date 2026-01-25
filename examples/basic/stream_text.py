import asyncio

from dotenv import load_dotenv
from openai.types.responses import ResponseTextDeltaEvent

from agents import Agent, Runner

load_dotenv()


async def main():
    agent = Agent(
        name="Joker",
        instructions="あなたは親切なアシスタントです。",
    )

    result = Runner.run_streamed(agent, input="短い冗談を5つ教えてください。")
    async for event in result.stream_events():
        if event.type == "raw_response_event" and isinstance(event.data, ResponseTextDeltaEvent):
            print(event.data.delta, end="", flush=True)


if __name__ == "__main__":
    asyncio.run(main())
