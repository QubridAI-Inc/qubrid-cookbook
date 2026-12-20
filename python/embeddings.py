import os
from openai import OpenAI

client = OpenAI(base_url="https://api.qubrid.com/api/v1", api_key=os.environ["QUBRID_API_KEY"])

texts = ["How do I reset my password?", "Steps to change your password", "Our office is closed on Monday"]
result = client.embeddings.create(model="BAAI/bge-large-en-v1.5", input=texts)
question, *others = [item.embedding for item in result.data]


def similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (sum(x * x for x in a) ** 0.5 * sum(y * y for y in b) ** 0.5)


for text, vector in zip(texts[1:], others):
    print(f"{similarity(question, vector):.2f}  {text}")
