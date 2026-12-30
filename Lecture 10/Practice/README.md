# 🎤 Lecture 10: interview questions

Answer out loud, then check.

### Q1. What does ANN stand for, and what does it actually approximate?

<details><summary>👀 Check answer</summary>

**Approximate Nearest Neighbor.** It does not compute distances inaccurately — it narrows millions of vectors down to a small set of promising candidates and runs exact math on those. It misses a neighbor only when that vector was never examined.

</details>

### Q2. How is `Recall@K` calculated?

<details><summary>👀 Check answer</summary>

`Recall@K = (true nearest neighbors recovered) / K`. If exact search returns `A..J` and ANN recovers 8 of them in its top 10, `Recall@10 = 8/10 = 0.8 (80%)`.

</details>

### Q3. Explain IVF (Inverted File Index) in plain words.

<details><summary>👀 Check answer</summary>

During index build, vectors are clustered into regions, each represented by a **centroid**, storing an inverted list `centroid → [vector IDs]`. At query time, compare the query to the centroids first and search only the closest region(s).

</details>

### Q4. What is the IVF boundary problem, and how do you fix it?

<details><summary>👀 Check answer</summary>

A query near a cluster border can have its true nearest neighbor just across the line in another cluster. Fix it by probing **multiple closest clusters** (`nprobe`) instead of just 1 — trading speed for higher recall.

</details>

### Q5. How much work does IVF save for 1M vectors in 1,000 balanced lists with 5 probes?

<details><summary>👀 Check answer</summary>

Instead of scanning all **1,000,000** vectors, you check the 1,000 centroids and scan roughly **5 × 1,000 = 5,000 candidate vectors** (~200× fewer).

</details>

### Q6. Explain HNSW using the road analogy.

<details><summary>👀 Check answer</summary>

Top layers have few nodes and long edges (**highways**) for huge jumps toward the right region. Lower layers add more nodes (**main roads → local streets**) for fine-grained search. Layer 0 contains every vector.

</details>

### Q7. Why doesn't HNSW connect every node to every other node?

<details><summary>👀 Check answer</summary>

Connecting 1M nodes to all 1M others recreates `O(N²)` edges and destroys scalability. HNSW keeps the graph sparse using the **`M`** parameter (max connections per node).

</details>

### Q8. Why isn't HNSW just pure greedy search?

<details><summary>👀 Check answer</summary>

Following only the single closest immediate neighbor can trap the search in a local pocket. Real HNSW tracks **multiple promising candidates** during exploration to find better neighbors.

</details>

### Q9. Why is HNSW more memory-hungry than IVF?

<details><summary>👀 Check answer</summary>

IVF mainly stores vectors plus cluster lists. HNSW stores **raw vectors + graph neighbor edges + multiple layers**, which adds significant RAM overhead at millions of vectors.

</details>

### Q10. IVF vs HNSW — summarize the difference in one line each.

<details><summary>👀 Check answer</summary>

**IVF:** divide vector space into regions and search promising neighborhoods. **HNSW:** connect vectors in a hierarchical graph and navigate from coarse jumps to fine local search.

</details>

### Q11. Does HNSW understand the meaning of words?

<details><summary>👀 Check answer</summary>

No. The **embedding model** creates semantic geometry; HNSW only sees numeric vectors and `distance(A, B)` to navigate that geometry efficiently.

</details>

### Q12. What is quantization, and how much RAM do `float16` and `1-byte` save vs `float32`?

<details><summary>👀 Check answer</summary>

Representing high-precision floats using lower precision. For `float32` (4 bytes), `float16` (2 bytes) cuts storage **2×**, and `1 byte` (`int8`) cuts it **4×**.

</details>

### Q13. Walk through Product Quantization (PQ) for a 1,536-dim `float32` vector split into 96 chunks.

<details><summary>👀 Check answer</summary>

`1,536` dims ÷ `96` chunks = `16` dims per sub-vector. Each chunk's subspace is clustered into `256` centroids (`2⁸ = 1 byte` ID). Storing 96 centroid IDs takes **`96 bytes`** instead of `1,536 × 4 = 6,144 bytes` — a **64× compression** (lossy).

</details>

### Q14. What are the 5 layers of a practical vector database, and why does metadata filtering matter?

<details><summary>👀 Check answer</summary>

Original data, vector representation, similarity/distance metric, ANN index, and **metadata filtering**. Real apps almost never ask only "nearest vectors" — they add structured constraints like `language = Hindi AND genre = Comedy AND year >= 2020`.

</details>

### Q15. Do you always need a separate vector database like Pinecone or Qdrant?

<details><summary>👀 Check answer</summary>

No. For smaller/moderate scale or when you want relational SQL + vectors together, **`pgvector`** adds `VECTOR(D)` columns plus `HNSW` and `IVFFlat` indexes directly inside PostgreSQL.

</details>

## 🧩 Scenario

You have **50M documents** with **1,536-dim `float32`** embeddings (~307 GB raw), strict **RAM budget**, and queries that always filter by `tenant_id` and `year >= 2023`. How would you reason about HNSW vs IVF vs PQ vs `pgvector`?

<details><summary>👀 Check answer</summary>

Raw `float32` already takes ~307 GB — adding full HNSW graphs could easily double that RAM. To fit the RAM budget and stay fast, consider **quantization** (`int8` ≈ 4× smaller, or **PQ** for 16×–64× lossy compression) or **IVF** (lower index RAM than HNSW, tune `nprobe` for desired `Recall@K`). Make sure the store supports **metadata/payload filtering** efficiently on `tenant_id` and `year`. At 50M vectors with multi-tenant filtering and tight SLAs, a dedicated vector DB (Qdrant/Pinecone/Weaviate) or sharded Postgres with `pgvector` + partitioning makes sense — always benchmark `Recall@K` and p95 latency on real filtered queries.

</details>
