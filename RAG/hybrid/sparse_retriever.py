import re
from rank_bm25 import BM25Okapi

def tokenize(text:str)->list[str]:
    words=re.findall(
         r"[a-z0-9_]+",
         text.lower()
    )

    tokens=[]

    for word in words:
        tokens.append(word)

        if '-' in word:
            tokens.extend(
                part for part in word.split('_')
                if part
            )
    return tokens


class SparseRetriever:

    def __init__(self,documents:list[dict]):

        self.documents=documents

        self.corpus=[
            tokenize(doc['content'])
            for doc in documents
        ]

        self.bm25=(
            BM25Okapi(self.corpus)
            if self.corpus
            else None
        )


    def search(self,question:str,k:int=3)->list[dict]:
            if self.bm25 is None or k<=0:
                return []

            query_token=tokenize(question)

            if not query_token:
                return []

            scores=self.bm25.get_scores(query_token)

            query_words=set(query_token)

            ranked_indices = sorted(
            (
                i for i, tokens in enumerate(self.corpus)
                if query_words.intersection(tokens)
            ),
            key=lambda i: scores[i],
            reverse=True
        )[:k]

            result=[]

            for i in ranked_indices:
                doc=self.documents[i]

                result.append({
                    "id": doc["id"],
                "table_name": doc["table_name"],
                "content": doc["content"],
                "score": float(scores[i])
                })

            return result
            
        


    