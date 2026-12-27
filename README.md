# Qubrid Cookbook: OpenAI-compatible API examples

Short, complete examples for calling open and frontier AI models through one OpenAI-compatible API: GPT-OSS, Nemotron, Qwen, DeepSeek, Kimi, GLM, MiniMax and more. Each file runs on its own, with no framework. For something bigger, start from an [example app](#example-apps).

[Get an API key](https://www.qubrid.com/console) · [Models and prices](MODELS.md) · [Docs](https://www.qubrid.com/docs) · [Discord](https://discord.com/invite/Btsqxa6ZnQ)

## Set up

1. Create a key in the [console](https://www.qubrid.com/console). Usage is prepaid, from $5, with no subscription and no fee when credits are added. A new account gets 20 free calls, once and with no card, on GPT-OSS 120B, NVIDIA Nemotron 3.5 Lightning, Nemotron 3.5 Content Safety and BGE Large EN v1.5. Every other model needs credits. In India, a top-up, from ₹199 by UPI, also brings 200 free calls a day for 30 days on GPT-OSS 120B, Nemotron 3.5 Lightning, Nemotron 3.5 Content Safety and BGE Large EN v1.5.
2. Put it in your environment: `export QUBRID_API_KEY="your key"`
3. Install the OpenAI SDK: `pip install openai` or `npm install openai`. The cURL examples need nothing else.

## Examples

| What it does | Python | JavaScript | cURL |
|---|---|---|---|
| Ask a model a question | [chat.py](python/chat.py) | [chat.mjs](javascript/chat.mjs) | [chat.sh](curl/chat.sh) |
| Show the answer as it is written | [stream.py](python/stream.py) | [stream.mjs](javascript/stream.mjs) | [stream.sh](curl/stream.sh) |
| Let the model call your functions | [tools.py](python/tools.py) | [tools.mjs](javascript/tools.mjs) | |
| Get answers as JSON you can trust | [json_output.py](python/json_output.py) | | |
| Answer questions from your documents (RAG) | [rag.py](python/rag.py) | | |
| Compare text by meaning (embeddings) | [embeddings.py](python/embeddings.py) | [embeddings.mjs](javascript/embeddings.mjs) | [embeddings.sh](curl/embeddings.sh) |
| Ask about an image | [vision.py](python/vision.py) | [vision.mjs](javascript/vision.mjs) | [vision.sh](curl/vision.sh) |
| Compare models on speed and cost | [compare_models.py](python/compare_models.py) | | |

Everything except the image example works with the free calls of a new account.

## Example apps

| App | Made with |
|---|---|
| [Chat page with a model picker](apps/nextjs-chat) | Next.js, [AI SDK](https://github.com/QubridAI-Inc/ai-sdk-provider) |
| [Agent that answers from your files](apps/langgraph-agent) | LangGraph, [LangChain](https://github.com/QubridAI-Inc/langchain-qubrid) |

## Popular models

| Model | Made by | Context | Input / output per 1M tokens | Model ID |
|---|---|---|---|---|
| [NVIDIA Nemotron 3.5 Lightning](https://www.qubrid.com/models/nemotron-3.5-lightning) (20 free calls) | NVIDIA | 256K | $0.03 / $0.12 | `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` |
| [GPT-OSS 120B](https://www.qubrid.com/models/gpt-oss-120b) (20 free calls) | OpenAI | 128K | $0.025 / $0.14 | `openai/gpt-oss-120b` |
| [Qwen4 35B A3B](https://www.qubrid.com/models/qwen4-35b-a3b) | Qwen | 1M | $0.08 / $0.45 | `qwen4-35b-a3b-sg` |
| [MiniMax M4](https://www.qubrid.com/models/minimax-m4) | MiniMax | 1M | $1.00 / $3.88 | `MiniMax-M4` |
| [Amazon Ergo 1.0](https://www.qubrid.com/models/amazon-ergo-1.0) | Amazon | 1M | $1.50 / $4.15 | `amazon-ergo-1.0` |
| [GLM 5.4](https://www.qubrid.com/models/glm-5.4) | Z.ai | 1M | $1.75 / $5.50 | `glm-5.4-sg` |
| [Kimi K3.1 Pro](https://www.qubrid.com/models/kimi-k3.1-pro) | Moonshot AI | 1M | $2.30 / $12.02 | `kimi-k3.1-pro` |
| [DeepSeek V4.1 Flash](https://www.qubrid.com/models/deepseek-v4.1-flash) | DeepSeek | 1M | $0.36 / $1.42 | `deepseek-v4.1-flash` |

[All 68 current models, with prices and model IDs](MODELS.md)

## Switch from OpenAI or OpenRouter

Change two lines, and set `model` to a [Qubrid model ID](MODELS.md):

```python
client = OpenAI(
    base_url="https://api.qubrid.com/api/v1",
    api_key=os.environ["QUBRID_API_KEY"],
)
```

More: [coming from OpenRouter](https://www.qubrid.com/openrouter-alternative) · [use Qubrid in Cursor](https://www.qubrid.com/docs/cursor) · [in Continue](https://www.qubrid.com/docs/continue) · [API reference](https://www.qubrid.com/docs/api-reference)

## Read more

- [Muse Glimmer Pricing: API Cost per 1M Tokens](https://www.qubrid.com/blog/muse-glimmer-pricing-api-cost-per-1m-tokens)
- [GLM-5.3-Flash: Benchmarks, API Pricing, and the Complete Developer Guide](https://www.qubrid.com/blog/glm-53-flash-benchmarks-api-pricing-and-the-complete-developer-guide)
- [Qwen3.8-27B Benchmarks: Official and Independent Results](https://www.qubrid.com/blog/qwen38-27b-benchmarks-official-and-independent-results)
- [GLM-5.3 API Is Now Live on Qubrid AI: Benchmarks, Architecture, Pricing, and How to Call It](https://www.qubrid.com/blog/glm-5-3-api-now-live-on-qubrid-ai)

Found a problem, or missing an example? Open an issue. Licensed under [MIT](LICENSE).
