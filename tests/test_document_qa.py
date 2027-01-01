
import json

from config import CHUNKS_FILE

from main import run_pipeline


def main():

    if not CHUNKS_FILE.exists():

        print("Run python ingest.py first.")

        return

    with open(
        CHUNKS_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        chunks = json.load(file)

    selected_chunk = next(
        (
            chunk
            for chunk in chunks
            if chunk["metadata"]["source"] == "technova.txt"
            and "Arjun Kumar" in chunk["text"]
            and "Chief Executive Officer" in chunk["text"]
        ),
        None
    )

    if selected_chunk is None:

        print("Required test chunk not found.")

        return

    context = selected_chunk["text"]

    question = "Who is the CEO of TechNova?"

    print("Source:", selected_chunk["metadata"]["source"])

    print("\nSelected context:\n", context)

    result = run_pipeline(
        question,
        context
    )

    print("\n========== FINAL RESULT ==========")

    print("Question:", question)

    print("Answer:", result["answer"])

    print("Status:", result["status"])

    print(
        f"Total time: {result['total_time']:.2f}s"
    )


if __name__ == "__main__":

    main()
