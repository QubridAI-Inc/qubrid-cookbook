#!/usr/bin/env bash
curl -sS --fail-with-body https://api.qubrid.com/api/v1/chat/completions \
  -H "Authorization: Bearer $QUBRID_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3.7-flash", "max_tokens": 2000,
       "messages": [{"role": "user", "content": [
         {"type": "text", "text": "Describe this image in one sentence."},
         {"type": "image_url", "image_url": {"url": "https://www.qubrid.com/share/logo.png"}}]}]}'
