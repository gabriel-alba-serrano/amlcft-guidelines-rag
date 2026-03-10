import chromadb
from sentence_transformers import SentenceTransformer
from src.config import COLLECTION_NAME, EMBEDDING_MODEL, TOP_K, VECTOR_STORE_DIR

embedding_model = SentenceTransformer(EMBEDDING_MODEL)

def get_query_embedding(query: str):
    return embedding_model.encode(query).tolist()

def retrieve_context(query: str, persist_dir=VECTOR_STORE_DIR, k: int = TOP_K):
    chroma_client = chromadb.PersistentClient(path=persist_dir)
    collection = chroma_client.get_collection(name=COLLECTION_NAME)

    query_embedding = get_query_embedding(query)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=k
    )

    return results
