
from ingestion.pipeline import ingest_documents

from config import CHUNKS_FILE


def main():

    print("=" * 55)
    print("AGENTIC RAG - DOCUMENT INGESTION PIPELINE")
    print("=" * 55)

    chunks, stats = ingest_documents()

    print("\n" + "=" * 55)
    print("INGESTION SUMMARY")
    print("=" * 55)

    print("Total files:", stats["total_files"])

    print(
        "Processed files:",
        stats["processed_files"]
    )

    print(
        "Duplicate files:",
        stats["duplicate_files"]
    )

    print(
        "Empty files:",
        stats["empty_files"]
    )

    print(
        "Failed files:",
        stats["failed_files"]
    )

    print(
        "Total characters:",
        stats["total_characters"]
    )

    print(
        "Total chunks:",
        stats["total_chunks"]
    )

    if chunks:

        average_size = sum(
            len(chunk["text"])
            for chunk in chunks
        ) / len(chunks)

        print(
            f"Average chunk size: {average_size:.2f}"
        )

    print(
        f"Total time: {stats['total_time']:.4f}s"
    )

    print("Output file:", CHUNKS_FILE)

    if chunks:

        print("\n========== SAMPLE CHUNK ==========")

        sample = chunks[0]

        print("Chunk ID:", sample["chunk_id"])

        print("Source:", sample["metadata"]["source"])

        print("Page:", sample["metadata"]["page"])

        print("Text:\n", sample["text"])

    else:

        print("\nNo chunks generated.")

        print("Add documents to data/raw and retry.")


if __name__ == "__main__":

    main()
