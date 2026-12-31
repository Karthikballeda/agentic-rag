
from agents.critic import verify_answer


context = """
TechNova is a fictional technology company.
Its CEO is Arjun Kumar.
Its headquarters is in Hyderabad.
It has 250 employees.
"""

question = "Who is the CEO of TechNova?"

test_cases = [
    {
        "answer": "Arjun Kumar is the CEO of TechNova.",
        "expected": "PASS"
    },
    {
        "answer": "Ravi Sharma is the CEO of TechNova.",
        "expected": "FAIL"
    },
    {
        "answer": "Arjun Kumar is the CEO and he is 45 years old.",
        "expected": "FAIL"
    },
    {
        "answer": "TechNova has 250 employees.",
        "expected": "FAIL"
    }
]

correct = 0

for index, test in enumerate(test_cases, start=1):

    verdict = verify_answer(
        question,
        context,
        test["answer"]
    )

    if verdict == test["expected"]:
        correct += 1

    print(f"\nTest Case {index}")
    print("Answer:", test["answer"])
    print("Expected:", test["expected"])
    print("Actual:", verdict)

accuracy = correct / len(test_cases) * 100

print(f"\nCritic Accuracy: {accuracy:.2f}%")
