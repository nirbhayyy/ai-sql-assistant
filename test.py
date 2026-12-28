from mcp_server.database import engine

from mcp_server.sql_validator import (
    build_validation_schema,
    validate_columns
)

from RAG.database_connection import EXCLUDED_TABLES

from sqlalchemy import inspect


inspector = inspect(engine)

allowed_tables = {
    table
    for table in inspector.get_table_names(schema="public")
    if table not in EXCLUDED_TABLES
}

schema = build_validation_schema(
    engine,
    allowed_tables
)

queries = [

    "SELECT name FROM customers",

    "SELECT salary FROM customers",

    "SELECT price FROM customers",

    "SELECT c.name FROM customers c",

    "SELECT COUNT(*) FROM orders",

    "SELECT * FROM products",

    """
    SELECT c.name, SUM(o.quantity) AS total
    FROM customers c
    JOIN orders o ON c.c_id = o.c_id
    GROUP BY c.name
    ORDER BY total DESC
    """,

    """
    SELECT c_id
    FROM customers c
    JOIN orders o ON c.c_id = o.c_id
    """,

    "SELECT * FROM auth_user"
]

for query in queries:

    status, message = validate_columns(
        query,
        schema
    )

    print("Query:", query)
    print("Status:", status)
    print("Message:", message)
    print("-" * 50)