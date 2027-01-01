

MODEL_NAME = "qwen2.5:1.5b"

OLLAMA_URL = "http://localhost:11434"

TEMPERATURE = 0.0

CONTEXT_WINDOW = 2048

MAX_OUTPUT_TOKENS = 256

NUM_GPU = 0

KEEP_ALIVE = "5m"

MAX_ATTEMPTS = 2

# =====================================
# Day 2 - Document ingestion settings
# =====================================

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

RAW_DATA_DIR = BASE_DIR / "data" / "raw"

PROCESSED_DATA_DIR = BASE_DIR / "data" / "processed"

CHUNKS_FILE = PROCESSED_DATA_DIR / "chunks.json"

CHUNK_SIZE = 500

CHUNK_OVERLAP = 100

SUPPORTED_EXTENSIONS = {
    ".pdf",
    ".docx",
    ".txt"
}
