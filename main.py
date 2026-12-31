
import time

from agents.generator import generate_answer
from agents.critic import verify_answer
from config import MAX_ATTEMPTS


def run_pipeline(question, context):

    start_time = time.perf_counter()

    feedback = ""
    history = []

    for attempt in range(1, MAX_ATTEMPTS + 1):

        print(f"\n========== ATTEMPT {attempt} ==========")

        # ---------------------------------
        # 1. Generator Agent
        # ---------------------------------

        print("\n[Generator Agent]")

        generator_start = time.perf_counter()

        answer = generate_answer(
            question,
            context,
            feedback
        )

        generator_time = (
            time.perf_counter() - generator_start
        )

        print("Answer:", answer)
        print(f"Time: {generator_time:.2f}s")

        # ---------------------------------
        # 2. Rule-Based Abstention Handling
        # ---------------------------------

        if answer.strip().rstrip(".").lower() == "insufficient information":

            print("\n[Rule-Based Check]")
            print("Generator abstained.")
            print("Skipping Critic verification.")

            history.append({
                "attempt": attempt,
                "answer": answer,
                "verdict": "ABSTAIN",
                "generator_time": generator_time,
                "critic_time": 0.0
            })

            return {
                "answer": "Insufficient information.",
                "status": "ABSTAIN",
                "verified": False,
                "attempts": attempt,
                "total_time": (
                    time.perf_counter() - start_time
                ),
                "history": history
            }

        # ---------------------------------
        # 3. Critic Agent
        # ---------------------------------

        print("\n[Critic Agent]")

        critic_start = time.perf_counter()

        verdict = verify_answer(
            question,
            context,
            answer
        )

        critic_time = (
            time.perf_counter() - critic_start
        )

        print("Verdict:", verdict)
        print(f"Time: {critic_time:.2f}s")

        history.append({
            "attempt": attempt,
            "answer": answer,
            "verdict": verdict,
            "generator_time": generator_time,
            "critic_time": critic_time
        })

        # ---------------------------------
        # 4. Successful Verification
        # ---------------------------------

        if verdict == "PASS":

            return {
                "answer": answer,
                "status": "PASS",
                "verified": True,
                "attempts": attempt,
                "total_time": (
                    time.perf_counter() - start_time
                ),
                "history": history
            }

        # ---------------------------------
        # 5. Self-Correction Feedback
        # ---------------------------------

        feedback = (
            f"The previous answer was rejected: {answer}\n"
            "Recheck the context carefully. "
            "Remove unsupported information and "
            "answer only what the context supports."
        )

        if attempt < MAX_ATTEMPTS:
            print("\nRetrying generation...")

    # ---------------------------------
    # 6. Fallback After Maximum Attempts
    # ---------------------------------

    return {
        "answer": (
            "Unable to produce a verified answer "
            "using the supplied context."
        ),
        "status": "FAIL",
        "verified": False,
        "attempts": MAX_ATTEMPTS,
        "total_time": (
            time.perf_counter() - start_time
        ),
        "history": history
    }


# ---------------------------------
# 7. Main Program
# ---------------------------------

if __name__ == "__main__":

    context = """
    TechNova is a fictional technology company.
    It was founded in 2026.
    Its CEO is Arjun Kumar.
    Its headquarters is in Hyderabad.
    It has 250 employees.

    TechNova develops artificial intelligence
    and cloud computing solutions.

    Its main product is NovaAI, an enterprise
    knowledge management platform.
    """

    print("=" * 45)
    print("AGENTIC RAG - GENERATOR CRITIC PIPELINE")
    print("=" * 45)

    print("Type exit to stop.")

    while True:

        question = input("\nEnter your question: ").strip()

        if question.lower() == "exit":
            print("Exiting Agentic RAG pipeline...")
            break

        if not question:
            continue

        result = run_pipeline(question, context)

        print("\n========== FINAL RESULT ==========")

        print("Answer:", result["answer"])
        print("Status:", result["status"])
        print("Verified:", result["verified"])
        print("Attempts:", result["attempts"])
        print(f"Total Time: {result['total_time']:.2f}s")

        print("==================================")
