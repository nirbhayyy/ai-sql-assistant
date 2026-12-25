from RAG.hybrid.schema_builder import build_sql_document
from mcp_server.database import engine

documents = build_sql_document(engine)

for doc in documents:

    print(doc["id"])
    print(doc["content"])
    print("-" * 50)

print("Total documents:", len(documents))