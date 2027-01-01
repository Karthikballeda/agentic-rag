
import json
import time

from config import (
    RAW_DATA_DIR,
    PROCESSED_DATA_DIR,
    CHUNKS_FILE,
    SUPPORTED_EXTENSIONS
)

from ingestion.document_loader import load_document

from ingestion.preprocessor import preprocess_documents

from ingestion.chunker import create_chunks

from ingestion.deduplicator import calculate_file_hash


def ingest_documents():

    start_time = time.perf_counter()

    RAW_DATA_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    PROCESSED_DATA_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    files = sorted([
        file
        for file in RAW_DATA_DIR.rglob("*")
        if file.is_file()
        and file.suffix.lower() in SUPPORTED_EXTENSIONS
    ])

    all_chunks = []

    seen_hashes = set()

    stats = {
        "total_files": len(files),
        "processed_files": 0,
        "duplicate_files": 0,
        "empty_files": 0,
        "failed_files": 0,
        "total_chunks": 0,
        "total_characters": 0
    }

    print(f"\nFound {len(files)} supported documents.")

    for file_path in files:

        print("\n" + "=" * 50)
        print("Processing:", file_path.name)

        file_start = time.perf_counter()

        try:

            # Step 1: Duplicate detection

            document_id = calculate_file_hash(
                file_path
            )

            if document_id in seen_hashes:

                print("Duplicate document. Skipping.")

                stats["duplicate_files"] += 1

                continue

            # Step 2: Extract document content

            extraction_start = time.perf_counter()

            documents = load_document(file_path)

            extraction_time = (
                time.perf_counter() - extraction_start
            )

            if not documents:

                print("No extractable text found.")

                stats["empty_files"] += 1

                continue

            # Step 3: Text preprocessing

            cleaned_documents = preprocess_documents(
                documents
            )

            if not cleaned_documents:

                print("No usable text after preprocessing.")

                stats["empty_files"] += 1

                continue

            for document in cleaned_documents:

                document["metadata"]["source_path"] = (
                    file_path.relative_to(
                        RAW_DATA_DIR
                    ).as_posix()
                )

            character_count = sum(
                len(document["text"])
                for document in cleaned_documents
            )

            # Step 4: Text chunking

            chunking_start = time.perf_counter()

            chunks = create_chunks(
                cleaned_documents,
                document_id
            )

            chunking_time = (
                time.perf_counter() - chunking_start
            )

            if not chunks:

                stats["empty_files"] += 1

                continue

            all_chunks.extend(chunks)

            seen_hashes.add(document_id)

            stats["processed_files"] += 1

            stats["total_chunks"] += len(chunks)

            stats["total_characters"] += character_count

            file_time = (
                time.perf_counter() - file_start
            )

            print("Document ID:", document_id[:16])
            print("Characters:", character_count)
            print("Chunks created:", len(chunks))

            print(
                f"Extraction time: {extraction_time:.4f}s"
            )

            print(
                f"Chunking time: {chunking_time:.4f}s"
            )

            print(
                f"Total file time: {file_time:.4f}s"
            )

        except Exception as error:

            stats["failed_files"] += 1

            print("Processing failed:", error)

    # Step 5: Save processed chunks

    with open(
        CHUNKS_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            all_chunks,
            file,
            indent=4,
            ensure_ascii=False
        )

    stats["total_time"] = (
        time.perf_counter() - start_time
    )

    return all_chunks, stats
