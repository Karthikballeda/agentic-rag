
from langchain_ollama import ChatOllama

from config import (
    MODEL_NAME,
    OLLAMA_URL,
    TEMPERATURE,
    CONTEXT_WINDOW,
    MAX_OUTPUT_TOKENS,
    NUM_GPU,
    KEEP_ALIVE
)


llm = ChatOllama(
    model=MODEL_NAME,
    base_url=OLLAMA_URL,
    temperature=TEMPERATURE,
    num_ctx=CONTEXT_WINDOW,
    num_predict=MAX_OUTPUT_TOKENS,
    num_gpu=NUM_GPU,
    keep_alive=KEEP_ALIVE
)


def get_llm():
    return llm
