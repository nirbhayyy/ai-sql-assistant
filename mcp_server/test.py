import json

from sqlalchemy import inspect
from mcp_server.database import engine
from mcp_server.sql_executor import execute_sql
from mcp_server.sql_validator import build_validation_schema
from RAG.database_connection import EXCLUDED_TABLES

inspector = inspect(engine)

allowed_tables = {
    table
    for table in inspector.get_table_names(schema="public")
    if table not in EXCLUDED_TABLES
}

schema = build_validation_schema(engine, allowed_tables)

queries = [
    "SELECT * FROM customers LIMIT 5",
    "SELECT p_name, price FROM products LIMIT 5",
    "SELECT SUM(quantity) FROM orders",
    "SELECT * FROM customers",
    "SELECT * FROM auth_user",
    "DELETE FROM customers",
    "SELECT salary FROM customers",
    "SELECT pg_sleep(10) FROM customers"
]

for query in queries:

    result = execute_sql(query, schema)

    print("Query:", query)
    print(json.dumps(result, indent=4))
    print("-" * 60)