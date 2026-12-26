def reciprocal_rank_fusion(
    dense_result: list[dict],
    sparse_result: list[dict],
    k: int = 60,
    top_k: int = 3
) -> list[dict]:

    if k <= 0:
        raise ValueError("K must be positive")

    if top_k <= 0:
        return []

    score = {}
    documents = {}

    for result in [dense_result, sparse_result]:

        seen = set()

        for rank, doc in enumerate(result, start=1):

            doc_id = doc["id"]

            if doc_id in seen:
                continue

            seen.add(doc_id)

            if doc_id not in score:

                score[doc_id] = 0.0

                documents[doc_id] = {
                    "id": doc_id,
                    "table_name": doc["table_name"],
                    "content": doc["content"]
                }

            score[doc_id] += 1 / (k + rank)

    ranked_ids = sorted(
        score,
        key=lambda doc_id: score[doc_id],
        reverse=True
    )

    fused_result = []

    for doc_id in ranked_ids[:top_k]:

        fused_result.append({
            **documents[doc_id],
            "rrf_score": score[doc_id]
        })

    return fused_result