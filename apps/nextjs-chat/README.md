# Chat app with Next.js and the AI SDK

A small chat page where people pick an open model and see its answer as it is written. It uses the [Qubrid provider for the AI SDK](https://github.com/QubridAI-Inc/ai-sdk-provider).

## Run it

You need Node.js 22 or newer and an API key from the [Qubrid console](https://app.qubrid.com).

```bash
npm install
cp env.example .env.local
npm run dev
```

Put your key in `.env.local`, then open http://localhost:3000.

## Change it

- **Models:** edit `app/models.js`. Any chat model ID from the [model list](https://www.qubrid.com/models) works.
- **Instructions and length:** edit `system` and `maxOutputTokens` in `app/api/chat/route.js`.

## Before you put it online

Anyone who can open the page can spend your credits. Add a sign-in and a limit per person first, and give the app [its own API key with a spend limit](https://www.qubrid.com/docs/api-keys). The key stays on the server and never reaches the browser.
