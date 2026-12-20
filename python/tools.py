import json
import os
from openai import OpenAI

client = OpenAI(base_url="https://api.qubrid.com/api/v1", api_key=os.environ["QUBRID_API_KEY"])

MODEL = "openai/gpt-oss-120b"


def get_weather(city):
    """Your own function. This one always says rain."""
    return {"city": city, "forecast": "rain", "high_f": 54}


tools = [{
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "Current weather for a city",
        "parameters": {
            "type": "object",
            "properties": {"city": {"type": "string"}},
            "required": ["city"],
        },
    },
}]

messages = [{"role": "user", "content": "Do I need an umbrella in Boston?"}]
message = client.chat.completions.create(model=MODEL, messages=messages, tools=tools, max_tokens=2000).choices[0].message

if message.tool_calls:
    messages.append(message)
    for call in message.tool_calls:
        result = get_weather(**json.loads(call.function.arguments))
        messages.append({"role": "tool", "tool_call_id": call.id, "content": json.dumps(result)})
    message = client.chat.completions.create(model=MODEL, messages=messages, tools=tools, max_tokens=2000).choices[0].message

print(message.content)
