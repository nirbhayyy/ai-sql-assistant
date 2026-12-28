from mcp_server.sql_validator import extract_columns
from pprint import pprint

query = """
SELECT c.name, SUM(o.quantity) AS total
FROM customers c
JOIN orders o ON c.c_id = o.c_id
WHERE c.city = 'Pune'
GROUP BY c.name
ORDER BY total DESC
"""

pprint(extract_columns(query))