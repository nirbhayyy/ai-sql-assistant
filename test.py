from mcp_server.sql_validator import validate_function

queries = [
    "SELECT COUNT(*) FROM customers",

    "SELECT SUM(quantity) FROM orders",

    "SELECT AVG(price) FROM products",

    "SELECT UPPER(name) FROM customers",

    "SELECT DATE_TRUNC('month', order_date) FROM orders",

    "SELECT pg_sleep(100)",

    "SELECT pg_read_file('example.txt')",

    "SELECT unknown_function(name) FROM customers",

    "SELECT name FROM customers"
]

for query in queries:

    status, message = validate_function(query)

    print("Query:", query)
    print("Status:", status)
    print("Message:", message)
    print("-" * 50)