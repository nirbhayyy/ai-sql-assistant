from sympy import public
import sys
from pathlib import Path
BASE_DIR=Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from mcp.server.fastmcp import FastMCP
from sqlalchemy import inspect
from mcp_server.database import engine
from RAG.database_connection import EXCLUDED_TABLES

from RAG.database_connection import get_relationships as fetch_reletionship 




mcp=FastMCP('AI sql Assistants')

@mcp.tool()
def health_check() -> str:
    """Check whether the MCP server is running."""

    return "MCP Server is running successfully"

@mcp.tool()
def list_tables()->list[str]:
    """Return available tables in PostgreSQL."""
    inspector=inspect(engine)
    tables=inspector.get_table_names(schema='public')

    return [ table for table in tables
    if table not in EXCLUDED_TABLES ]

@mcp.tool()
def get_table_schema(table_name:str)->dict:
    """Retrieve column names, data types, nullable
    constraints and primary keys for a given table."""

    if table_name not in list_tables():
        return {"error": "Table does not exist or access denied"}

    inspector=inspect(engine)
    colunms=inspector.get_columns(
        table_name,
        schema='public'
    )

    pk=inspector.get_pk_constraint(
        table_name,
        schema='public'
    )

    schema=[]

    for col in colunms:
        schema.append({
            'column_name':col['name'],
            "data_type": str(col["type"]),
            "nullable": col["nullable"],
            "primary_key": col["name"] in
                pk["constrained_columns"]
        })

    return {
        'table_name':table_name,
        'columns':schema
    }

@mcp.tool()
def  get_relationships() -> list[dict]:
    """Retrieve foreign key relationships between
    authorized database tables to generate accurate SQL JOINs."""

    allow_table=set(list_tables())

    relationship=fetch_reletionship(engine)

    return [relation for relation in relationship 
    if relation['source_table'] in allow_table 
    and relation['target_table'] in allow_table]

@mcp.tool()
def retrieve_schema(question: str) -> dict:
    """Retrieve relevant database schema using
    semantic search for a natural language question."""
    schema=load_schema()







if __name__=='__main__':
    mcp.run(transport="stdio")  