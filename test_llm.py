
from langchain_ollama import ChatOllama
import time

llm = ChatOllama(
    model="qwen2.5:1.5b",
    base_url="http://localhost:11434",
    temperature=0.1,
    num_ctx=2048,
    num_predict=256,
    num_gpu=0
)

question = input("Enter your question: ")

start = time.perf_counter()

response = llm.invoke(question)

end = time.perf_counter()

print("\nGenerated Answer:")
print(response.content)

print(f"\nExecution Time: {end - start:.2f} seconds")
