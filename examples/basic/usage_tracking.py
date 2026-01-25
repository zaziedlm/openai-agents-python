import asyncio

from dotenv import load_dotenv
from pydantic import BaseModel

from agents import Agent, Runner, Usage, function_tool

load_dotenv()


class Weather(BaseModel):
    city: str
    temperature_range: str
    conditions: str


@function_tool
def get_weather(city: str) -> Weather:
    """指定した都市の現在の天気を返す。"""
    return Weather(city=city, temperature_range="14-20C", conditions="晴れ、風あり")


def print_usage(usage: Usage) -> None:
    print("\n=== 使用量 ===")
    print(f"入力トークン: {usage.input_tokens}")
    print(f"出力トークン: {usage.output_tokens}")
    print(f"合計トークン: {usage.total_tokens}")
    print(f"リクエスト数: {usage.requests}")
    for i, request in enumerate(usage.request_usage_entries):
        print(f"  {i + 1}: 入力 {request.input_tokens}, 出力 {request.output_tokens}")


async def main() -> None:
    agent = Agent(
        name="Usage Demo",
        instructions="あなたは簡潔なアシスタントです。必要に応じてツールを使ってください。",
        tools=[get_weather],
    )

    result = await Runner.run(agent, "東京の天気は？")

    print("\n最終出力:")
    print(result.final_output)

    # ランのコンテキストから使用量を参照する。
    print_usage(result.context_wrapper.usage)


if __name__ == "__main__":
    asyncio.run(main())
