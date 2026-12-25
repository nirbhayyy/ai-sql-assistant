from RAG.hybrid.schema_builder import build_sql_document
from RAG.hybrid.dense_retriever import(index_schema,dense_serach)

from RAG.hybrid.sparse_retriever import (
    SparseRetriever
)

from mcp_server.database import engine


documents = build_sql_document(engine)

retriever = SparseRetriever(documents)

results = retriever.search(
    question="Show p_id and price",
    k=2
)

for result in results:

    print("Table:", result["table_name"])
    print("Score:", result["score"])
    print(result["content"])
    print("-" * 50)