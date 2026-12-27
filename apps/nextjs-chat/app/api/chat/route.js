import { qubrid } from '@qubrid/ai-sdk-provider';
import { convertToModelMessages, streamText } from 'ai';
import { MODELS } from '../../models';

const MOST_CHARACTERS = 50_000;

export async function POST(request) {
  const { messages, model } = await request.json();
  if (!Object.hasOwn(MODELS, model)) return new Response('Unknown model', { status: 400 });
  if (!Array.isArray(messages) || JSON.stringify(messages).length > MOST_CHARACTERS) {
    return new Response('This chat is too long. Start a new one.', { status: 413 });
  }
  const result = streamText({
    model: qubrid(model),
    system: 'You are a helpful assistant. Keep answers short.',
    messages: await convertToModelMessages(messages),
    maxOutputTokens: 4000, // thinking and answer together
    abortSignal: request.signal, // stops paying for an answer nobody reads
  });
  return result.toUIMessageStreamResponse({ onError: () => 'The model could not answer. Please try again.' });
}
