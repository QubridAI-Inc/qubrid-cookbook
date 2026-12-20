#!/usr/bin/env bash
curl -sS --fail-with-body https://api.qubrid.com/api/v1/embeddings \
  -H "Authorization: Bearer $QUBRID_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "BAAI/bge-large-en-v1.5", "input": "How do I reset my password?"}'
