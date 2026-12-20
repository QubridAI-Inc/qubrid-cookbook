#!/usr/bin/env bash
curl -sS -N --fail-with-body https://api.qubrid.com/api/v1/chat/completions \
  -H "Authorization: Bearer $QUBRID_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16", "stream": true, "max_tokens": 2000,
       "messages": [{"role": "user", "content": "Explain what a GPU does, in three sentences."}]}'
