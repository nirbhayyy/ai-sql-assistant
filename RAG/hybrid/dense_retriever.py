import chromadb
from sentence_transformers import SentenceTransformer
from pathlib import Path
import hashlib


BASE_DIR = Path(__file__).resolve().parents[2]

model=SentenceTransformer('all-MiniLM-L6-v2')
client=chromadb.PersistentClient(path=str(BASE_DIR/'schema_vectorstore'))

def get_collections(database_id:str):
    collection_id=hashlib.sha256(
        database_id.encode()
    ).hexdigest()[:32]

    collection=client.get_or_create_collection(
        name=f'schema_{collection_id}',
        metadata={'hnsw:space': 'cosine'}


    )

    return collection


def index_schema(documents:list[dict],database_id:str):
    collection=get_collections(database_id)

    if not documents:
        existing_ids=collection.get()['ids']

        if existing_ids:
            collection.delete(ids=existing_ids)

        return 0

    ids=[doc['id'] for doc in documents]
    texts=[doc['content'] for doc in documents ]

    metadats=[
        {'table_name':doc['table_name']}
         for doc in documents
    ]

    embedding=model.encode(
        texts,
        normalize_embeddings=True
    ).tolist()

    collection.upsert(
        ids=ids,
        documents=texts,
        embeddings=embedding,
        metadatas=metadats
    )

    existing_ids=set(collection.get()['ids'])
    state_ids=existing_ids-set(ids)

    if state_ids:
        collection.delete(ids=list(state_ids))

    return len(documents)


def dense_serach(question:str,database_ids:str,k:int=3)->list[dict]:
    collecton=get_collections(database_ids)
    count=collecton.count()

    if count==0 or k<=0 or not question.strip():
        return []

    query_embbeding=model.encode(question,normalize_embeddings=True).tolist()


    result=collecton.query(
        query_embeddings=[query_embbeding],
        n_results=min(k,count)
    )

    retrive=[]

    for i in range(len(result['ids'][0])):
        retrive.append({
            'id':result['ids'][0][i],
            "table_name": result["metadatas"][0][i]["table_name"],
            "content": result["documents"][0][i],
            "distance": result["distances"][0][i]

        })

    return retrive