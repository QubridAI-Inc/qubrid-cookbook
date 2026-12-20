import os
from openai import OpenAI

client = OpenAI(base_url="https://api.qubrid.com/api/v1", api_key=os.environ["QUBRID_API_KEY"])

reply = client.chat.completions.create(
    model="qwen3.7-flash",
    messages=[{
        "role": "user",
        "content": [
            {"type": "text", "text": "Describe this image in one sentence."},
            {"type": "image_url", "image_url": {"url": "https://www.qubrid.com/share/logo.png"}},
        ],
    }],
    max_tokens=2000,
)
print(reply.choices[0].message.content)
