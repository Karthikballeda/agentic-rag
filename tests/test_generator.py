
from agents.generator import generate_answer


context = """
TechNova is a fictional technology company.
It was founded in 2026.
Its CEO is Arjun Kumar.
Its headquarters is in Hyderabad.
It has 250 employees.
"""

question = "Who is the CEO of TechNova?"

answer = generate_answer(question, context)

print("Question:", question)
print("Generated Answer:", answer)
