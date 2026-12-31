import asyncio

from agent.graph import build_graph
from langchain_core.messages import HumanMessage


async def main():

    graph = await build_graph()

    questions = [
        "How many customers are from Pune?",
        "What tables are available?",
        "Show the top 5 products by revenue.",
        "Delete all customers."
    ]

    for question in questions:

        print("\n" + "=" * 70)
        print("Question:", question)
        print("=" * 70)

        result = await graph.ainvoke(
            {
                "messages": [
                    HumanMessage(content=question)
                ],
                "sql_attempts": 0,
                "failed_queries": [],
                "last_sql": "",
                "last_error": "",
                "sql_success": False
            },
            config={"recursion_limit": 25}
        )

        for message in result["messages"]:
            message.pretty_print()

        print("\n--- SQL Execution Tracking ---")

        print("SQL attempts:", result["sql_attempts"])
        print("Failed queries:", result["failed_queries"])
        print("Last SQL:", result["last_sql"])
        print("Last error:", result["last_error"])
        print("SQL success:", result["sql_success"])


if __name__ == "__main__":
    asyncio.run(main())