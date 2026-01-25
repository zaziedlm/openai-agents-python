import asyncio
from typing import Annotated

from dotenv import load_dotenv
from pydantic import BaseModel, Field

from agents import Agent, Runner, function_tool

load_dotenv()


class Weather(BaseModel):
    city: str = Field(description="都市名")
    temperature_range: str = Field(description="摂氏の気温レンジ")
    conditions: str = Field(description="天候")


@function_tool
def get_weather(city: Annotated[str, "天気を取得する都市名"]) -> Weather:
    """指定した都市の現在の天気を返す。"""
    print("[debug] get_weather called")
    return Weather(city=city, temperature_range="14-20C", conditions="晴れ、風あり")


agent = Agent(
    name="Hello world",
    instructions="あなたは親切なエージェントです。",
    tools=[get_weather],
)


async def main():
    result = await Runner.run(agent, input="東京の天気は？")
    print(result.final_output)
    # 東京の天気は晴れです。


if __name__ == "__main__":
    asyncio.run(main())
