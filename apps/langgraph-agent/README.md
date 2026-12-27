# Agent with LangGraph that answers from your files

A small terminal agent. It searches the text files in `notes/`, uses a calculator for sums, and remembers the conversation. It uses [langchain-qubrid](https://github.com/QubridAI-Inc/langchain-qubrid).

## Run it

You need Python 3.10 or newer and an API key from the [Qubrid console](https://app.qubrid.com).

```bash
pip install -r requirements.txt
export QUBRID_API_KEY="your key"
python agent.py
```

Try: *What does it cost to ship three $20 shirts, and can I return them?* Then: *And with express?*

## Change it

- **Files:** put your own `.md` files in `notes/`. The text the agent finds is sent to the model.
- **Model:** change the model ID in `agent.py`. Pick one that lists **Tool calling** in the [model list](https://www.qubrid.com/models).
- **Tools:** write a Python function with `@tool` and add it to `TOOLS`.
