# 🎤 Lecture 11: interview questions

Answer out loud, then check.

### Q1. What does RAG stand for, and what problem does it solve?

<details><summary>👀 Check answer</summary>

**Retrieval-Augmented Generation.** It gives an LLM access to private, domain-specific or up-to-date documents (like company policies) at query time without retraining the model or pasting everything into the system prompt.

</details>

### Q2. Why not just put all company policy PDFs inside the system prompt?

<details><summary>👀 Check answer</summary>

It breaks context-window limits as documents grow, sends (and bills for) every page on every single API call, slows down TTFT, and adds distracting noise. RAG retrieves only the small set of relevant chunks.

</details>

### Q3. Why do we split documents into chunks instead of embedding an entire PDF as one vector?

<details><summary>👀 Check answer</summary>

A single vector for a 200-page PDF smears dozens of topics together (poor search precision) and can't fit neatly into the prompt context. Small chunks isolate specific facts and keep prompts lean.

</details>

### Q4. Why is chunk overlap important?

<details><summary>👀 Check answer</summary>

Without overlap, a fact can get severed right across a chunk boundary (e.g., `"Refund policy for clothing is"` in chunk 1 and `"3 days"` in chunk 2). Overlap (e.g. `1–1000`, `801–1800`) preserves complete context across splits.

</details>

### Q5. Walk through the two RAG pipelines (ingestion vs query).

<details><summary>👀 Check answer</summary>

**Ingestion (offline):** extract text → chunk (with overlap) → batch embed → generate deterministic IDs → upsert into vector DB with metadata (`source`, `chunk`, `text`). **Query (runtime):** embed user question with the same model/dims → query vector DB for `top_k` → inject retrieved text into prompt with strict grounding rules → generate answer.

</details>

### Q6. Why store the raw chunk `text` and `source` inside vector DB metadata?

<details><summary>👀 Check answer</summary>

Because the vector itself is just numbers — the LLM needs the actual **readable text** in its prompt! Storing `source` and `chunk` also lets you cite where the answer came from and debug bad retrievals.

</details>

### Q7. Why use a deterministic ID (like SHA-256 of `source:chunk:text`) instead of a random UUID during ingestion?

<details><summary>👀 Check answer</summary>

So re-running the ingestion script is **idempotent**: unchanged chunks overwrite the same ID instead of creating duplicate records in the vector DB.

</details>

### Q8. What happens if ingestion uses `text-embedding-3-small` at 1,024 dims, and query time uses 1,536 dims (or a different model)?

<details><summary>👀 Check answer</summary>

The Pinecone/vector DB query either **errors** (dimension mismatch) or returns **meaningless matches** (different vector spaces). Both pipelines must match model **and** dimensions.

</details>

### Q9. What is a namespace in a vector database like Pinecone used for?

<details><summary>👀 Check answer</summary>

Logical partitioning inside one index — e.g. keeping `"policies"`, `"orders"`, or different tenants isolated so queries only search the intended subset.

</details>

### Q10. Why should your RAG prompt include an explicit fallback phrase like *"I don't have that information in the company documents"*?

<details><summary>👀 Check answer</summary>

Without an explicit escape hatch, an LLM tries to be helpful and guesses from training data (hallucinating a wrong company policy) whenever retrieved context doesn't contain the answer.

</details>

### Q11. What does `top_k = 4` control in RAG, and what happens if `top_k` is too small or too large?

<details><summary>👀 Check answer</summary>

How many chunks are retrieved and injected into the prompt. Too small (e.g. `1`) risks missing the right chunk; too large (e.g. `50`) inflates token cost, slows TTFT and adds noise.

</details>

### Q12. Does RAG completely eliminate hallucinations?

<details><summary>👀 Check answer</summary>

No — it dramatically reduces them by grounding answers in retrieved facts, but the LLM can still misread context or fabricate details if retrieval is weak or prompt rules aren't reinforced with evals/validation.

</details>

### Q13. In `rag_demo.py`, notice that a question about something *not* in the policy docs gets refused. What check makes that reliable in production?

<details><summary>👀 Check answer</summary>

Combining a **similarity-score threshold** (don't blindly pass irrelevant low-score chunks), **strict grounding instructions**, and automated **groundedness/faithfulness evals**.

</details>

## 🧩 Scenario

Your e-commerce RAG support bot answers *"You have 30 days to return clothing"* when the real policy PDF says **3 days** — and the sentence happens to straddle page 2 and page 3. Diagnose what likely went wrong and list 3 concrete fixes.

<details><summary>👀 Check answer</summary>

Likely cause: **chunk boundary split** separated `"clothing returns"` from `"3 days"` so retrieval missed the exact number, and without a strict fallback prompt the LLM hallucinated a common generic policy (`30 days`). **Fixes:** (1) Add **chunk overlap** (e.g., 15–20%) so boundary facts stay intact; (2) Tighten the **system prompt** to answer *only* from retrieved context and explicitly refuse if missing; (3) Add a **similarity threshold** and inspect retrieved chunks + `top_k` on real test queries.

</details>
