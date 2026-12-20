import json
import os
from openai import OpenAI

client = OpenAI(base_url="https://api.qubrid.com/api/v1", api_key=os.environ["QUBRID_API_KEY"])

schema = {
    "type": "object",
    "properties": {
        "name": {"type": "string"},
        "company": {"type": "string"},
        "wants": {"type": "string"},
        "urgent": {"type": "boolean"},
    },
    "required": ["name", "company", "wants", "urgent"],
    "additionalProperties": False,
}

email = "Hi, this is Dana from Acme Robotics. Our trial ends tomorrow and we need an invoice today. Thanks!"
reply = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[{"role": "user", "content": f"Pull the details out of this email:\n\n{email}"}],
    response_format={"type": "json_schema", "json_schema": {"name": "lead", "strict": True, "schema": schema}},
    max_tokens=2000,
)
lead = json.loads(reply.choices[0].message.content)
print(json.dumps(lead, indent=2))
