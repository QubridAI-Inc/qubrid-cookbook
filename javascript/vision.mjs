import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.qubrid.com/api/v1", apiKey: process.env.QUBRID_API_KEY });

const reply = await client.chat.completions.create({
  model: "qwen3.7-flash",
  messages: [{
    role: "user",
    content: [
      { type: "text", text: "Describe this image in one sentence." },
      { type: "image_url", image_url: { url: "https://www.qubrid.com/share/logo.png" } },
    ],
  }],
  max_tokens: 2000,
});
console.log(reply.choices[0].message.content);
