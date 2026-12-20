"""Answer questions from your own text: find the closest passages, then let the model answer from them only."""
import os
import sys
from openai import OpenAI

client = OpenAI(base_url="https://api.qubrid.com/api/v1", api_key=os.environ["QUBRID_API_KEY"])

# Replace these with passages from your own documents.
passages = [
    "Refunds: we refund any order within 30 days if the item is unused.",
    "Shipping: orders leave our warehouse in 2 business days. Express takes 1.",
    "Warranty: devices are covered for 2 years from the day you buy them. Batteries are covered for 1 year.",
    "Support: chat is open Monday to Friday, 9 AM to 6 PM Eastern.",
]


def embed(texts):
    return [item.embedding for item in client.embeddings.create(model="BAAI/bge-large-en-v1.5", input=texts).data]


def similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (sum(x * x for x in a) ** 0.5 * sum(y * y for y in b) ** 0.5)


question = " ".join(sys.argv[1:]) or "My battery died after 18 months. Does the warranty cover it?"
# This embedding model finds passages better when a question starts with this instruction.
question_vector, *vectors = embed([f"Represent this sentence for searching relevant passages: {question}", *passages])
ranked = sorted(zip(passages, vectors), key=lambda pair: similarity(question_vector, pair[1]), reverse=True)
context = "\n".join(passage for passage, _ in ranked[:2])
print(f"Question: {question}\n\nClosest passages:\n{context}\n")

reply = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {"role": "system", "content": "Answer in one or two sentences, using only the passages. If they don't cover it, say you don't know."},
        {"role": "user", "content": f"Passages:\n{context}\n\nQuestion: {question}"},
    ],
    max_tokens=2000,
)
print("Answer:", reply.choices[0].message.content)
