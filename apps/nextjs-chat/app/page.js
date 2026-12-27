'use client';

import { useChat } from '@ai-sdk/react';
import { useState } from 'react';
import { MODELS } from './models';

export default function Chat() {
  const [model, setModel] = useState(Object.keys(MODELS)[0]);
  const [input, setInput] = useState('');
  const { messages, sendMessage, status, stop, error } = useChat();
  const busy = status === 'submitted' || status === 'streaming';

  function send(event) {
    event.preventDefault();
    if (busy || !input.trim()) return;
    sendMessage({ text: input }, { body: { model } });
    setInput('');
  }

  return (
    <main>
      <header>
        <h1>Chat with open models</h1>
        <select aria-label="Model" value={model} onChange={(e) => setModel(e.target.value)}>
          {Object.entries(MODELS).map(([id, name]) => <option key={id} value={id}>{name}</option>)}
        </select>
      </header>

      <section aria-live="polite">
        {messages.map((message) => (
          <article key={message.id} className={message.role}>
            {message.parts.map((part, i) => {
              if (part.type === 'text') return <p key={i}>{part.text}</p>;
              if (part.type === 'reasoning' && part.text) return <details key={i}><summary>Thinking</summary><p>{part.text}</p></details>;
              return null;
            })}
          </article>
        ))}
        {status === 'submitted' && <p className="note">Waiting for the model…</p>}
        {error && <p className="note" role="alert">{error.message}</p>}
      </section>

      <form onSubmit={send}>
        <input aria-label="Message" placeholder="Ask something" value={input} onChange={(e) => setInput(e.target.value)} />
        {busy ? <button type="button" onClick={stop}>Stop</button> : <button disabled={!input.trim()}>Send</button>}
      </form>
    </main>
  );
}
