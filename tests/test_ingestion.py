
import time

from ingestion.chunker import (
    fixed_size_chunking,
    recursive_chunking
)

from ingestion.preprocessor import clean_text

from ingestion.deduplicator import calculate_text_hash


def test_preprocessing():

    raw_text = (
        "Python    is a programming language."
        "\n\n\n"
        "It is used in AI."
    )

    cleaned = clean_text(raw_text)

    expected = (
        "Python is a programming language."
        "\n\n"
        "It is used in AI."
    )

    assert cleaned == expected

    print("Preprocessing test: PASS")


def test_hashing():

    text1 = "Agentic RAG"
    text2 = "Agentic RAG"
    text3 = "Traditional RAG"

    assert (
        calculate_text_hash(text1)
        == calculate_text_hash(text2)
    )

    assert (
        calculate_text_hash(text1)
        != calculate_text_hash(text3)
    )

    print("Hashing test: PASS")


def compare_chunking():

    text = """
Retrieval-Augmented Generation combines information
retrieval with large language models.

Traditional RAG retrieves relevant documents and
provides them as context to a language model.

Agentic RAG introduces intelligent agents that can
evaluate retrieved information, rewrite queries,
verify generated answers, and perform self-correction.

Vector databases store embeddings and enable semantic
similarity search across large document collections.

Document chunking is important because language models
have limited context windows.
"""

    text = clean_text(text)

    chunk_size = 150
    chunk_overlap = 30

    start = time.perf_counter()

    fixed_chunks = fixed_size_chunking(
        text,
        chunk_size,
        chunk_overlap
    )

    fixed_time = time.perf_counter() - start

    start = time.perf_counter()

    recursive_chunks = recursive_chunking(
        text,
        chunk_size,
        chunk_overlap
    )

    recursive_time = time.perf_counter() - start

    print("\n========== FIXED-SIZE CHUNKING ==========")

    for index, chunk in enumerate(
        fixed_chunks,
        start=1
    ):

        print(f"\nChunk {index}:")
        print(chunk)
        print("Length:", len(chunk))

    print("\n========== RECURSIVE CHUNKING ==========")

    for index, chunk in enumerate(
        recursive_chunks,
        start=1
    ):

        print(f"\nChunk {index}:")
        print(chunk)
        print("Length:", len(chunk))

    assert all(
        len(chunk) <= chunk_size
        for chunk in fixed_chunks
    )

    assert all(
        len(chunk) <= chunk_size
        for chunk in recursive_chunks
    )

    print("\n========== COMPARISON ==========")

    print("Fixed chunks:", len(fixed_chunks))

    print("Recursive chunks:", len(recursive_chunks))

    print(f"Fixed time: {fixed_time:.6f}s")

    print(f"Recursive time: {recursive_time:.6f}s")

    print("Chunk size validation: PASS")


if __name__ == "__main__":

    test_preprocessing()

    test_hashing()

    compare_chunking()
