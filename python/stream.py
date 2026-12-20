import os
from openai import OpenAI

client = OpenAI(base_url="https://api.qubrid.com/api/v1", api_key=os.environ["QUBRID_API_KEY"])

stream = client.chat.completions.create(
    model="nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16",
    messages=[{"role": "user", "content": "Explain what a GPU does, in three sentences."}],
    max_tokens=2000,
    stream=True,
)
for chunk in stream:
    if chunk.choices and chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
print()
