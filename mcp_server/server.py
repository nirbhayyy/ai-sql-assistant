import sys
from pathlib import Path
from threading import Lock

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from mcp.server.fastmcp import FastMCP
from sqlalchemy import inspect

from mcp_server.database import engine

from RAG.database_connection import (
    EXCLUDED_TABLES,
    get_relationships as fetch_relationships
)

from RAG.hybrid.retriever import HybridRetriever
from mcp_server.sql_executor import execute_sql as run_sql
from mcp_server.sql_validator import build_validation_schema

# Initialize MCP server
mcp = FastMCP("AI SQL Assistant")


# Create hybrid retriever
hybrid_retriever = HybridRetriever(
    engine=engine,
    database_id="local_test_db"
)

retriever_lock = Lock()


@mcp.tool()
def health_check() -> str:
    """Check whether the MCP server is running."""

    return "MCP Server is running successfully"


@mcp.tool()
def list_tables() -> list[str]:
    """Return available tables in PostgreSQL."""

    inspector = inspect(engine)

    tables = inspector.get_table_names(
        schema="public"
    )

    return [
        table for table in tables
        if table not in EXCLUDED_TABLES
    ]


@mcp.tool()
def get_table_schema(table_name: str) -> dict:
    """Retrieve column names, data types, nullable
    constraints and primary keys for a given table."""

    if table_name not in list_tables():
        return {
            "error": "Table does not exist or access denied"
        }

    inspector = inspect(engine)

    columns = inspector.get_columns(
        table_name,
        schema="public"
    )

    pk = inspector.get_pk_constraint(
        table_name,
        schema="public"
    )

    primary_keys = pk.get("constrained_columns") or []

    schema = []

    for col in columns:

        schema.append({
            "column_name": col["name"],
            "data_type": str(col["type"]),
            "nullable": col["nullable"],
            "primary_key": col["name"] in primary_keys
        })

    return {
        "table_name": table_name,
        "columns": schema
    }


@mcp.tool()
def get_relationships() -> list[dict]:
    """Retrieve foreign key relationships between
    available database tables to generate accurate SQL JOINs."""

    allowed_tables = set(list_tables())

    relationships = fetch_relationships(engine)

    return [
        relation for relation in relationships
        if relation["source_table"] in allowed_tables
        and relation["target_table"] in allowed_tables
    ]


@mcp.tool()
def retrieve_schema(
    question: str,
    top_k: int = 3
) -> dict:
    """Retrieve relevant database schemas for a natural
    language question using semantic search, BM25,
    reciprocal rank fusion and foreign key expansion.

    Use this tool before generating SQL queries."""

    if not question.strip():
        return {
            "error": "Question cannot be empty"
        }

    if not 1 <= top_k <= 10:
        return {
            "error": "top_k must be between 1 and 10"
        }

    with retriever_lock:

        if not hybrid_retriever.initialized:
            hybrid_retriever.initialize()

        results = hybrid_retriever.search(
            question=question,
            top_k=top_k
        )

    return {
        "question": question,
        "matched_tables": len(results),
        "tables": [
            {
                "table_name": doc["table_name"],
                "schema": doc["content"],
                "rrf_score": doc.get("rrf_score"),
                "retrieval_reason": doc.get(
                    "retrieval_reason",
                    "hybrid"
                )
            }
            for doc in results
        ]
    }

@mcp.tool()
def execute_sql(sql:str)->dict:
    """
    Execute a validated PostgreSQL SELECT query.

    Retrieve the relevant database schema before generating SQL.
    Only authorized tables, columns and functions are allowed.

    Returns column names, query results, row count,
    truncation status and execution time.
    """
    allow_tables=set(list_tables())
    schema=build_validation_schema(engine,allow_tables)

    return run_sql(sql,schema)
      
if __name__ == "__main__":
    mcp.run(transport="streamable-http")