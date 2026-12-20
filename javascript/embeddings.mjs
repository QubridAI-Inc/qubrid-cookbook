import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.qubrid.com/api/v1", apiKey: process.env.QUBRID_API_KEY });

const texts = ["How do I reset my password?", "Steps to change your password", "Our office is closed on Monday"];
const result = await client.embeddings.create({ model: "BAAI/bge-large-en-v1.5", input: texts, encoding_format: "float" });
const [question, ...others] = result.data.map((item) => item.embedding);

const dot = (a, b) => a.reduce((sum, x, i) => sum + x * b[i], 0);
const similarity = (a, b) => dot(a, b) / Math.sqrt(dot(a, a) * dot(b, b));

others.forEach((vector, i) => console.log(similarity(question, vector).toFixed(2), texts[i + 1]));
