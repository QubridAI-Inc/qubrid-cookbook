#!/usr/bin/env bash
curl -sS --fail-with-body https://api.qubrid.com/api/v1/chat/completions \
  -H "Authorization: Bearer $QUBRID_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "openai/gpt-oss-120b", "max_tokens": 1000,
       "messages": [{"role": "user", "content": "Write a haiku about GPUs."}]}'
