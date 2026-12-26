from RAG.hybrid.schema_builder import build_sql_document

from RAG.hybrid.dense_retriever import (
    index_schema,
    dense_serach
)

from RAG.hybrid.sparse_retriever import SparseRetriever
from RAG.hybrid.fusion import reciprocal_rank_fusion


class HybridRetriever:

    def __init__(self, engine, database_id: str):

        self.engine = engine
        self.database_id = database_id
        self.documents = []
        self.sparse_retriever = None
        self.initialized = False

    def initialize(self):

        self.initialized = False

        self.documents = build_sql_document(self.engine)

        index_schema(
            self.documents,
            self.database_id
        )

        self.sparse_retriever = SparseRetriever(self.documents)

        self.initialized = True

        return len(self.documents)

    def search(
        self,
        question: str,
        top_k: int = 3,
        candidate_k: int = 5
    ) -> list[dict]:

        if not self.initialized:
            raise ValueError("Retriever is not initialized")

        if not question.strip() or top_k <= 0:
            return []

        candidate_k = max(candidate_k, top_k)

        dense_result = dense_serach(
            question,
            self.database_id,
            k=candidate_k
        )

        sparse_result = self.sparse_retriever.search(
            question,
            k=candidate_k
        )

        result = reciprocal_rank_fusion(
            dense_result,
            sparse_result,
            top_k=top_k
        )

        return result

    def refresh(self):
        return self.initialize()