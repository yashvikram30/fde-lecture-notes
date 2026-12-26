# 🎤 Lecture 09: interview questions

Answer out loud, then check.

### Q1. Why did `List<Movie>` work in Lecture 08, and what two problems appear at scale?

<details><summary>👀 Check answer</summary>

With ~30 movies, memory is tiny and scanning all vectors is instant. At millions or billions of items, you hit two separate problems: **storage/memory** (how to hold all vectors) and **search efficiency** (how to find the closest ones fast).

</details>

### Q2. "Traditional databases like MySQL can't store vectors." True or false?

<details><summary>👀 Check answer</summary>

**False.** They can store vectors as JSON, binary/serialized blobs, or dedicated vector types. Storage alone isn't the bottleneck — **efficient similarity search** over millions of vectors is.

</details>

### Q3. How does vector search differ from traditional SQL search?

<details><summary>👀 Check answer</summary>

Traditional SQL checks exact/ordered conditions (`=`, `>`, `<`, `BETWEEN`, `LIKE`) and returns match / no match. Vector search asks for **nearest neighbors**: *"which K stored vectors are closest to query vector Q?"* with continuous similarity scores.

</details>

### Q4. What three conceptual pieces should a vector store hold per item?

<details><summary>👀 Check answer</summary>

**ID** (to identify what matched), **Vector** (the embedding), and **Metadata** (for hybrid filtering like `genre = 'Sci-Fi' AND year > 2010`).

</details>

### Q5. What is the difference in responsibility between the embedding model and the vector database?

<details><summary>👀 Check answer</summary>

The **embedding model** converts `meaning → numbers`. The **vector database** turns `numbers → efficient retrieval`. The database itself does not understand meaning.

</details>

### Q6. What is K-Nearest Neighbor (k-NN) search, and what does `K` mean?

<details><summary>👀 Check answer</summary>

Find the `K` stored vectors closest to the query vector. `K = 1` returns the single closest item; `K = 3` returns the top 3; `K = 10` returns the top 10.

</details>

### Q7. What is the time complexity of brute-force vector search, and roughly how many ops is 10M × 1,536?

<details><summary>👀 Check answer</summary>

`O(N × D)`, where `N` is the number of vectors and `D` is the dimension count. `10,000,000 × 1,536 ≈ 15.36 billion` dimension-level operations for **a single query**.

</details>

### Q8. How much raw memory do 1M and 100M vectors of 1,536 `float32` numbers take?

<details><summary>👀 Check answer</summary>

One `float32` is 4 bytes, so one vector is `1,536 × 4 = 6,144 bytes ≈ 6 KB`. **1M vectors ≈ 6 GB**; **100M vectors ≈ 600 GB** — before IDs, metadata, indexes, or replication.

</details>

### Q9. Why doesn't simply moving all vectors to disk/SSD fix brute-force search?

<details><summary>👀 Check answer</summary>

It solves RAM capacity, not latency. Every query still has to read huge amounts of vector data off disk/SSD, which is far slower than memory.

</details>

### Q10. What are the three broad costs of brute-force vector search?

<details><summary>👀 Check answer</summary>

1. Read/fetch the vectors. 2. Compute similarity/distance for each vector. 3. Select the top `K` (e.g. with a heap or selection strategy rather than sorting everything).

</details>

### Q11. What is the trade-off of exact nearest-neighbor search?

<details><summary>👀 Check answer</summary>

**100% accuracy** (guaranteed true top K because every vector is checked) vs **poor scalability** (latency and compute grow linearly with `N × D`).

</details>

### Q12. Why can't a normal B-Tree index speed up vector similarity search?

<details><summary>👀 Check answer</summary>

Normal indexes rely on a **single natural order** in 1D (like `age`: if `32 > 27`, discard everything `< 27`). Multi-dimensional vectors (`[2, 8]` vs `[5, 3]`) have no single natural ordering.

</details>

### Q13. How does a k-d tree work, and when does pruning work vs fail?

<details><summary>👀 Check answer</summary>

A k-d tree splits space one dimension at a time (e.g. `x`, then `y`) near the median. **Pruning works** when the query is far from the split boundary relative to the current best distance (e.g. `Q.x = 8`, split `x = 5`, best distance `1 < 3`), so the opposite side can be skipped. **Pruning fails** when the query is close to the boundary (e.g. `Q.x = 5.1`, boundary distance `0.1 < 2`), forcing us to search both sides.

</details>

### Q14. Why do k-d trees break down at 1,000+ dimensions?

<details><summary>👀 Check answer</summary>

With 1,000+ dividing boundaries, almost every query lies close to many boundaries. The tree can no longer prove opposite regions are irrelevant, so it visits 70–90%+ of the dataset — degrading back toward brute-force search.

</details>

## 🧩 Scenario

Your team plans to run semantic search over **50 million products** using **1,536-dim `float32`** embeddings. Estimate the raw vector memory, explain why brute force and a k-d tree won't meet low-latency SLAs, and state what goal your indexing strategy needs to hit.

<details><summary>👀 Check answer</summary>

Raw vector memory alone is `50,000,000 × 1,536 × 4 bytes ≈ 307.2 GB` (~**300 GB** raw, plus IDs, metadata, indexes and replication). Brute force requires `50M × 1,536 ≈ 76.8 billion` dimension-level ops per query. Putting vectors on disk just turns CPU bottlenecks into slow SSD I/O. A k-d tree won't save you because at 1,536 dimensions pruning fails and most of the tree gets inspected anyway. The indexing goal is to **search only a small fraction of vectors while still returning results very close to the true nearest neighbors** (the motivation for approximate nearest-neighbor indexing in vector databases).

</details>
