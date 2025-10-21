import os
from pathlib import Path

# Paths
BASE_DIR = Path(__file__).parent.parent
DOCS_PATH = BASE_DIR / "docs"
DATA_PATH = BASE_DIR / "data"
VECTOR_STORE_PATH = DATA_PATH / "vector_store"

# Ollama
OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "phi3:mini")

# Vector store
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "500"))
TOP_K = int(os.getenv("TOP_K", "4"))

# API
API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", "8000"))
