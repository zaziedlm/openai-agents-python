import asyncio
import random
from dataclasses import dataclass
from typing import Literal

from dotenv import load_dotenv

from agents import Agent, RunContextWrapper, Runner

load_dotenv()


@dataclass
class CustomContext:
    style: Literal["haiku", "pirate", "robot"]


def custom_instructions(
    run_context: RunContextWrapper[CustomContext], agent: Agent[CustomContext]
) -> str:
    context = run_context.context
    if context.style == "haiku":
        return "日本語で俳句のみ返してください。"
    elif context.style == "pirate":
        return "海賊口調で返してください。"
    else:
        return "ロボット風の口調で、語尾に「ピコピコ」をよく付けてください。"


agent = Agent(
    name="Chat agent",
    instructions=custom_instructions,
)


async def main():
    context = CustomContext(style=random.choice(["haiku", "pirate", "robot"]))
    print(f"使用スタイル: {context.style}\n")

    user_message = "ジョークを1つ教えてください。"
    print(f"ユーザー: {user_message}")
    result = await Runner.run(agent, user_message, context=context)

    print(f"アシスタント: {result.final_output}")


if __name__ == "__main__":
    asyncio.run(main())


"""
$ python examples/basic/dynamic_system_prompt.py

使用スタイル: haiku

ユーザー: ジョークを1つ教えてください。
アシスタント: 卵たちは
笑いこらえる殻の中
黄身こぼれそう

$ python examples/basic/dynamic_system_prompt.py
使用スタイル: robot

ユーザー: ジョークを1つ教えてください。
アシスタント: ピコピコ。ロボットはなぜサッカーが苦手？ ピコピコ。バグばかりキックするからです。ピコピコ。

$ python examples/basic/dynamic_system_prompt.py
使用スタイル: pirate

ユーザー: ジョークを1つ教えてください。
アシスタント: ヨーホー！海賊が学校へ行く理由？ さらなる「アール」発音のためだ！ハッハッハ！
"""
