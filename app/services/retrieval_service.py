from app.services.vector_service import collection
from app.services.embedding_service import create_embeddings

def serach_document(query:str,n_results:int=3):
    query_embedding=create_embeddings([query])
    result=collection.query(
        query_embeddings=query_embedding.tolist(),
        n_results=n_results
    )
    return result