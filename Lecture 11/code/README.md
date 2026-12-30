# Lecture 11 code: RAG (Retrieval-Augmented Generation)

No API key or third-party packages needed.

```bash
python3 rag_demo.py
```

| File | What it shows |
|---|---|
| `policies.json` | Sample e-commerce policy documents (`refund`, `payment`, `shipping`, `orders`) |
| `rag_demo.py` | Full RAG flow: overlapping chunking, deterministic SHA-256 IDs, idempotent namespace upsert, cosine `top_k` retrieval with `MIN_SCORE` threshold, strict grounding prompt, and safe refusal |

## Swapping in OpenAI + Pinecone

Replace `TinyTfEmbedder` with `openai_client.embeddings.create(model="text-embedding-3-small", dimensions=1024)`, replace `InMemoryVectorStore` with a Pinecone `Index`, and send the assembled prompt from `build_rag_prompt()` to your LLM.
