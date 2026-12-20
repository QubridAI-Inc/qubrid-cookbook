import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.qubrid.com/api/v1", apiKey: process.env.QUBRID_API_KEY });

const model = "openai/gpt-oss-120b";

// Your own function. This one always says rain.
const getWeather = ({ city }) => ({ city, forecast: "rain", high_f: 54 });

const tools = [{
  type: "function",
  function: {
    name: "get_weather",
    description: "Current weather for a city",
    parameters: { type: "object", properties: { city: { type: "string" } }, required: ["city"] },
  },
}];

const messages = [{ role: "user", content: "Do I need an umbrella in Boston?" }];
let { message } = (await client.chat.completions.create({ model, messages, tools, max_tokens: 2000 })).choices[0];

if (message.tool_calls?.length) {
  messages.push(message);
  for (const call of message.tool_calls) {
    const result = getWeather(JSON.parse(call.function.arguments));
    messages.push({ role: "tool", tool_call_id: call.id, content: JSON.stringify(result) });
  }
  ({ message } = (await client.chat.completions.create({ model, messages, tools, max_tokens: 2000 })).choices[0]);
}
console.log(message.content);
