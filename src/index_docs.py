import chromadb
from sentence_transformers import SentenceTransformer
from src.config import COLLECTION_NAME, EMBEDDING_MODEL, VECTOR_STORE_DIR

embedding_model = SentenceTransformer(EMBEDDING_MODEL)

def get_embedding(text: str):
    return embedding_model.encode(text).tolist()

def build_index(chunked_docs, persist_dir=VECTOR_STORE_DIR):
    chroma_client = chromadb.PersistentClient(path=persist_dir)
    collection = chroma_client.get_or_create_collection(name=COLLECTION_NAME)

    existing = collection.count()
    if existing > 0:
        print(f"La colección ya contiene {existing} documentos. Se añadirá contenido nuevo.")

    for idx, doc in enumerate(chunked_docs):
        embedding = get_embedding(doc["text"])
        collection.add(
            ids=[f"doc_{idx}"],
            embeddings=[embedding],
            documents=[doc["text"]],
            metadatas=[doc["metadata"]]
        )

    return collection
