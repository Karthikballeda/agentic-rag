
from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)

from config import (
    CHUNK_SIZE,
    CHUNK_OVERLAP
)

from ingestion.deduplicator import (
    calculate_text_hash
)


def fixed_size_chunking(
    text,
    chunk_size=CHUNK_SIZE,
    chunk_overlap=CHUNK_OVERLAP
):

    if chunk_size <= 0:
        raise ValueError(
            "Chunk size must be positive"
        )

    if not 0 <= chunk_overlap < chunk_size:
        raise ValueError(
            "Overlap must be smaller than chunk size"
        )

    chunks = []

    start = 0

    while start < len(text):

        end = min(
            start + chunk_size,
            len(text)
        )

        chunk = text[start:end]

        if chunk.strip():
            chunks.append(chunk)

        if end == len(text):
            break

        start += chunk_size - chunk_overlap

    return chunks


def recursive_chunking(
    text,
    chunk_size=CHUNK_SIZE,
    chunk_overlap=CHUNK_OVERLAP
):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        length_function=len,
        separators=[
            "\n\n",
            "\n",
            ". ",
            " ",
            ""
        ],
        keep_separator="end"
    )

    return splitter.split_text(text)


def create_chunks(documents, document_id):

    all_chunks = []

    chunk_index = 0

    for document in documents:

        text = document["text"]

        metadata = document["metadata"]

        text_chunks = recursive_chunking(text)

        for chunk_text in text_chunks:

            chunk_text = chunk_text.strip()

            if not chunk_text:
                continue

            chunk_index += 1

            chunk_id = calculate_text_hash(
                f"{document_id}:{chunk_index}:{chunk_text}"
            )

            chunk = {
                "chunk_id": chunk_id,
                "document_id": document_id,
                "text": chunk_text,
                "metadata": {
                    **metadata,
                    "chunk_index": chunk_index,
                    "character_count": len(chunk_text),
                    "chunk_size": CHUNK_SIZE,
                    "chunk_overlap": CHUNK_OVERLAP
                }
            }

            all_chunks.append(chunk)

    return all_chunks
