from RAG.hybrid.schema_builder import build_sql_document

from RAG.hybrid.relationship_expander import (
    expand_relationships
)

from RAG.database_connection import get_relationships
from mcp_server.database import engine


documents = build_sql_document(engine)

relationships = get_relationships(engine)

retrieved_docs = [
    doc for doc in documents
    if doc["table_name"] in {
        "customers", "products"
    }
]

print("Before expansion:")

for doc in retrieved_docs:
    print(doc["table_name"])


results = expand_relationships(
    retrieved_docs,
    documents,
    relationships
)

print("\nAfter expansion:")

for doc in results:
    print(
        doc["table_name"],
        doc.get("retrieval_reason", "hybrid")
    )