# 📚 Lecture 11: RAG (Retrieval-Augmented Generation)

> [!IMPORTANT]
> **The whole lecture in one line:** an LLM doesn't know your private company PDFs — so **chunk & embed** them once into a vector DB, **retrieve** only the top matching chunks for each question, and tell the LLM to answer **only from that context**.

🎤 **Test yourself:** [interview questions](Practice/README.md)  
💻 **Run it:** [Python demo](code/README.md)

## 🧠 1. The problem: private company knowledge

A raw LLM knows *"The capital of India is New Delhi."* It does **not** know:
- **Tomato**'s (food-delivery app) refund policy
- Your e-commerce site's `return_policy.pdf`, `payment.pdf`, or `orders.pdf`
- Any internal document uploaded after training cutoff

We already learned **conversation history** gives the model *chat memory*. Now we need **knowledge access**.

### Why not paste all policies into the system prompt?

| Pasting everything in system prompt | Using RAG |
|---|---|
| Blows up context window as PDFs grow | Retrieves only the **top K** relevant chunks |
| Pays for every PDF on **every** API call | Embeds PDFs **once**, queries cheaply |
| Slower TTFT & more distracting noise | Lean, focused context → better answers |

## 🧩 2. What RAG stands for

| Letter | Step | What happens |
|---|---|---|
| **R** | **Retrieval** | Embed the user's question → find the closest chunks in the vector DB |
| **A** | **Augmented** | Paste those retrieved chunks into the prompt as `COMPANY INFORMATION` |
| **G** | **Generation** | LLM writes the final answer **grounded only in that context** |

## ✂️ 3. Chunking & overlap

You can't embed an entire 200-page PDF as one vector — too coarse, and you can't fit 200 pages into a prompt. So split documents into **chunks** (e.g., 300 tokens in code, or ~1,000 words conceptually).

### Why overlap matters

Imagine a policy sentence falls right on a boundary:

```text
Chunk 1 (words 1–1000):    "...Refund policy of clothing item is"
Chunk 2 (words 1001–2000): "3 days from delivery..."
```

Split with **no overlap** and neither chunk has the complete fact! With **overlap** (e.g., `1–1000`, then `801–1800` — or token overlap in production):

```text
Chunk 1 (1–1000):   "...Refund policy of clothing item is 3 days..."
Chunk 2 (801–1800): "...Refund policy of clothing item is 3 days..."
```

The meaning stays intact across boundaries.

## 🔁 4. The two RAG pipelines

### Pipeline A — Ingestion (offline, run when docs change)

```mermaid
flowchart LR
    PDF["Policy PDFs"] --> TXT["Extract text"] --> CH["Chunk (+ overlap)"] --> EMB["Batch embed (text-embedding-3-small, 1024d)"] --> ID["SHA-256 deterministic ID"] --> UP["Upsert to Pinecone (namespace + metadata)"]
```

In the class code (`main.py`):
- Uses `tiktoken` (`cl100k_base`) to split into **300-token chunks**.
- Batches **100 chunks** per embedding API call (`text-embedding-3-small`, `1024` dimensions).
- Generates a **deterministic SHA-256 ID** from `source:chunk:text` so re-running ingestion **updates/overwrites** instead of duplicating!
- Stores `source`, `chunk`, and the raw `text` inside **metadata** so retrieval returns the actual words, not just a vector ID.
- Separates data with a Pinecone **namespace** (`"policies"`).

### Pipeline B — Query (runtime, every user question)

```mermaid
flowchart LR
    Q["User question"] --> EMB["Embed (same model & 1024d!)"] --> VDB["Pinecone query (top_k=4, namespace='policies')"] --> CTX["Assemble retrieved text into prompt"] --> LLM["LLM (strict grounding rules)"] --> A["Answer or refusal"]
```

> [!WARNING]
> **Match model AND dimensions!** Ingestion used `text-embedding-3-small` with `1024` dimensions, so query embedding **must** use the exact same model and `1024` dimensions (matching the Pinecone index).

## 🛡️ 5. Strict grounding prompt

Look at the exact safety instructions used in the class RAG app:

```text
You are an AI customer support assistant for our e-commerce company.

Answer the customer using ONLY the company information provided below.

If the answer is not available in the provided information, say:
"I don't have that information in the company documents."

COMPANY INFORMATION
{retrieved_chunks}
```

Giving an **explicit escape hatch** (*"say: I don't have that information..."*) prevents the LLM from guessing or inventing policies when retrieval returns nothing relevant.

## ❗ 6. Mistakes to avoid

| Mistake | Fix |
|---|---|
| Stuffing entire PDFs into the system prompt | Chunk, embed once, and retrieve only `top_k` |
| Splitting chunks with zero overlap | Add overlap so facts aren't cut in half at boundaries |
| Using different embedding models/dims for ingest vs query | Exact same model **and** dimension count |
| Forgetting raw `text` in vector metadata | Store `source`, `chunk`, and `text` so you can inject it into the prompt |
| Random IDs on re-ingestion | Use deterministic SHA-256 IDs so upserts stay idempotent |
| No fallback instruction in the prompt | Explicitly instruct the LLM to refuse when info isn't in the context |

## 📌 Seven lines to keep

1. **RAG = Retrieval + Augmented + Generation** — gives an LLM private, up-to-date knowledge without retraining.
2. Stuffing all PDFs into the system prompt fails on context limits, cost, latency and noise.
3. Split documents into **chunks** with **overlap** so facts aren't sliced across boundaries.
4. **Ingestion pipeline (offline):** extract → chunk → batch embed → deterministic ID → upsert with metadata & namespace.
5. **Query pipeline (runtime):** embed question (same model & dims) → top-K search → inject context → generate.
6. Store raw chunk `text` and `source` in metadata so retrieval feeds readable context to the LLM.
7. Always instruct the LLM to answer **only** from retrieved context and refuse when the answer is missing.
