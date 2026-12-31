
from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="qwen2.5:1.5b",
    temperature=0,
    num_ctx=2048,
    num_predict=128,
    num_gpu=0
)

# Example fictional company information
context = """
The company TechNova was founded in 2026.
Its CEO is Arjun Kumar.
Its headquarters is in Hyderabad.
The company has 250 employees.
"""

question = "How many employees does TechNova have?"

# Without external knowledge
print("\n--- WITHOUT CONTEXT ---")

response = llm.invoke(question)
print(response.content)

# With external knowledge
prompt = f"""
Answer the question using only the context below.

If the answer is not available in the context,
say "Insufficient information."

Context:
{context}

Question:
{question}

Answer:
"""

print("\n--- WITH CONTEXT ---")

response = llm.invoke(prompt)
print(response.content)
