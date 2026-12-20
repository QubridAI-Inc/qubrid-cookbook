"""Ask several models the same question, and compare their speed, length and cost."""
import os
import sys
import time
from openai import OpenAI

client = OpenAI(base_url="https://api.qubrid.com/api/v1", api_key=os.environ["QUBRID_API_KEY"])

MODELS = ["openai/gpt-oss-120b", "nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16"]
question = " ".join(sys.argv[1:]) or "A shirt costs $40 after a 20% discount. What did it cost before?"

for model in MODELS:
    start = time.perf_counter()
    reply = client.chat.completions.create(
        model=model, messages=[{"role": "user", "content": question}], max_tokens=4000,
    )
    seconds = time.perf_counter() - start
    billing = getattr(reply, "qubrid_billing", None) or {}
    print(f"\n{model}: {seconds:.1f} s, {reply.usage.completion_tokens} tokens, "
          f"${billing.get('normal_cost_usd', 0):.6f} at today's price")
    print(reply.choices[0].message.content)
