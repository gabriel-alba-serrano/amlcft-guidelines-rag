from src.load_docs import load_pdfs_from_folder
from src.chunking import chunk_documents
from src.index_docs import build_index

def main():
    docs = load_pdfs_from_folder("data/raw")
    chunked_docs = chunk_documents(docs)
    build_index(chunked_docs)
    print(f"Indexados {len(chunked_docs)} chunks")

if __name__ == "__main__":
    main()