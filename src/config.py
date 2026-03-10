from dotenv import load_dotenv
import os

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
VECTOR_STORE_DIR = "vector_store"
COLLECTION_NAME = "aml_guidelines"
CHUNK_SIZE = 900
CHUNK_OVERLAP = 150
TOP_K = 4
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
LLM_MODEL = "gpt-4.1-mini"
JUDGE_MODEL = "gpt-4.1"
ALLOWED_RISK_LEVELS = {"low", "medium", "high", "unknown"}


if not OPENAI_API_KEY:
    raise ValueError("Falta OPENAI_API_KEY en el archivo .env")
