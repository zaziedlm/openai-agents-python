import asyncio

from dotenv import load_dotenv

from agents import Agent, Runner

load_dotenv()


async def main():
    agent = Agent(
        name="Assistant",
        # Original prompt: "You only respond in haikus.".
        instructions="あなたは俳句の作者です。日本語で、五・七・五の17音、季語を1つ入れて、余韻のある俳句を1句だけ返してください。",
    )

    # Original prompt: "Tell me about recursion in programming.".
    result = await Runner.run(agent, "再帰についての俳句で詠んでください。")
    print(result.final_output)
    # Function calls itself,
    # Looping in smaller pieces,
    # Endless by design.


if __name__ == "__main__":
    asyncio.run(main())
