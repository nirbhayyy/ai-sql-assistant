from sqlalchemy import inspect

from mcp_server.database import engine

from mcp_server.sql_validator import (
    validate_sql,
    build_validation_schema,
    validate_table,
    validate_columns,
)

from RAG.database_connection import EXCLUDED_TABLES

inspector = inspect(engine)

allowed_tables = {
    table
    for table in inspector.get_table_names(
        schema="public"
    )
    if table not in EXCLUDED_TABLES
}

schema = build_validation_schema(
    engine,
    allowed_tables
)

queries = [
    "SELECT * FROM customers",

    "SELECT name FROM customers",

    "SELECT salary FROM customers",

    "SELECT * FROM auth_user",

    "SELECT SUM(quantity) FROM orders",

    "SELECT pg_sleep(100) FROM customers",

    "DELETE FROM customers",

    "SELECT * FROM customers; DROP TABLE customers",

    """
    SELECT c.name, SUM(o.quantity) AS total
    FROM customers c
    JOIN orders o ON c.c_id = o.c_id
    GROUP BY c.name
    ORDER BY total DESC
    """
]

for query in queries:

    status, message = validate_sql(
        query,
        schema
    )

    print("Query:", query)
    print("Status:", status)
    print("Message:", message)
    print("-" * 60)

