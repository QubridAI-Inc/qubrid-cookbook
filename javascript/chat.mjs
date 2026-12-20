import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.qubrid.com/api/v1", apiKey: process.env.QUBRID_API_KEY });

const reply = await client.chat.completions.create({
  model: "openai/gpt-oss-120b",
  messages: [{ role: "user", content: "Write a haiku about GPUs." }],
  max_tokens: 1000,
});
console.log(reply.choices[0].message.content);
