import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.qubrid.com/api/v1", apiKey: process.env.QUBRID_API_KEY });

const stream = await client.chat.completions.create({
  model: "nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16",
  messages: [{ role: "user", content: "Explain what a GPU does, in three sentences." }],
  max_tokens: 2000,
  stream: true,
});
for await (const chunk of stream) {
  process.stdout.write(chunk.choices[0]?.delta?.content ?? "");
}
console.log();
