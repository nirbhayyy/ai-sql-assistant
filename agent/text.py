import asyncio

from agent.graph import build_graph
from langchain_core.messages import HumanMessage


async def main():

    graph = await build_graph()

    result = await graph.ainvoke(
        {
            "messages": [
                HumanMessage(
                    content="How many customers are from Pune?"
                )
            ]
        },
        config={"recursion_limit": 15}
    )

    for message in result["messages"]:
        message.pretty_print()


if __name__ == "__main__":
    asyncio.run(main())