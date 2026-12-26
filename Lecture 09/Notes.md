# 🗄️ Lecture 09: Vector databases (search & storage at scale)

> [!IMPORTANT]
> **The whole lecture in one line:** traditional databases can *store* vectors — the hard problem is **searching millions of high-dimensional vectors fast**, because brute force is `O(N × D)` and classic tree indexes stop pruning in 1,000+ dimensions.

🎤 **Test yourself:** [interview questions](Practice/README.md)

## 📈 1. Why the Lecture 08 list worked — and when it breaks

With **30 movies**, keeping `List<Movie>` in memory and comparing against every vector is effortless. Now change the scale:

| Platform | Scale |
|---|---|
| Music streaming (Spotify) | Millions of songs |
| E-commerce | Hundreds of millions of products |
| Web search | Billions of webpages |

At that scale, `List<float[]>` breaks into **two separate engineering problems**:

1. **Storage / memory:** how do we store millions or billions of vectors?
2. **Search efficiency:** how do we find the closest vectors fast?

## 🗃️ 2. Why not just store vectors in MySQL?

> [!WARNING]
> Saying *"traditional databases cannot store vectors"* is **incorrect**.

MySQL/Postgres can store a vector as JSON, binary/serialized data, or a dedicated vector column. **Storage alone is not the main problem** — **efficient similarity search** over millions of vectors is.

## ⚖️ 3. Traditional DB search vs vector search

| | Traditional DB search | Vector search |
|---|---|---|
| **Query** | `WHERE id = 10`, `genre = 'Sci-Fi'`, `year >= 2010` | `Q = [0.2, 0.8, 0.3, ...]` |
| **Operators** | `=`, `>`, `<`, `BETWEEN`, `LIKE`, `JOIN`, `GROUP BY` | Distance / cosine similarity |
| **Question** | Which rows satisfy this condition? | Which **K stored vectors** are closest to `Q`? |
| **Result** | Match / no match (Yes / No) | Continuous similarity ranking |

Exact equality on floating-point embeddings is rarely useful. You want **Nearest Neighbor Search**: *"Give me the 10 movies closest to Interstellar (not Interstellar itself)."*

## 🧱 4. The simplest vector database from scratch

Forget Pinecone, Qdrant, Weaviate, Milvus or pgvector for a moment. What are the minimum parts?

### Step 1 — Store ID + Vector + Metadata

| Piece | Why you need it |
|---|---|
| **ID** | Know which movie/item matched (`M1`) |
| **Vector** | The embedding (`[0.21, 0.72, 0.13, ...]`) |
| **Metadata** | Hybrid filtering — e.g. *"similar to Interstellar WHERE `genre = Sci-Fi` AND `year > 2010`"* |

### Step 2 — Embed the query with the same model

```mermaid
flowchart LR
    Q[Text query] --> E["Embedding model (meaning → numbers)"] --> V[Query vector] --> DB["Vector database (numbers → fast retrieval)"]
```

| Embedding model | Vector database |
|---|---|
| Turns **meaning → numbers** | Turns **numbers → efficient retrieval** |

> [!TIP]
> The vector database does **not** understand that Interstellar is about space. The embedding model builds the representation; the vector DB searches it.

### Step 3 — Compare & return Top K (`k-NN`)

Calculate `similarity(Q, M)` for every stored vector, sort descending, and return the top **K** results (`K = 1` closest point, `K = 3` top 3, `K = 10` top 10). That is **K-Nearest Neighbor (k-NN) search**.

## 💸 5. Why brute-force search hurts at scale

Brute-force checks **every** vector. It has **three broad costs**:

1. Read / fetch the vectors
2. Compute similarity / distance for each vector
3. Pick the top K (full sort or a heap/selection strategy)

### Compute cost: `O(N × D)`

Every cosine similarity loops over all `D` dimensions (`A[i] × B[i]`). For **one query**:

| `N` (vectors) | `D` (dimensions) | Approximate dimension-level ops |
|---|---|---|
| 100 | 1,536 | 153,600 |
| **10,000,000** | **1,536** | **15,360,000,000 (15.36 billion)** |

### Storage / memory cost

One `float32` = **4 bytes**. One 1,536-dim vector = `1,536 × 4 = 6,144 bytes ≈ 6 KB`.

| Vectors | Raw vector size only |
|---|---|
| 1 | ≈ 6 KB |
| **1,000,000** | **≈ 6 GB** |
| **100,000,000** | **≈ 600 GB** |

That excludes IDs, metadata, indexes, replication and overhead.

### Why not just keep vectors on disk?

Moving vectors to SSD/disk saves RAM, but a brute-force query then has to **read huge amounts of data from disk for every search**. Disk I/O is far slower than memory, so that doesn't solve search latency.

## 🎯 6. Exact nearest-neighbor trade-off

| Exact (brute-force) search |
|---|
| ✅ **100% accuracy** — checks every vector, guaranteed true top K |
| ❌ **Poor scalability** — work grows linearly with `N × D` |

This motivates **vector indexing**: *can we skip vectors that clearly cannot be in the top K?*

## 🌳 7. Why normal DB indexes don't work

In **1D**, numbers have a single natural order (`0 — 10 — 20 — 30 — 40 — 50 — 60`). A B-Tree / binary search on `age = 32` sees `27` and **immediately discards everything smaller**.

In **2D+**, there is **no single natural order**:

```
A = [2, 8]
B = [5, 3]
```

By `x`, `A < B`. By `y`, `A > B`. You cannot put vectors on a single number line.

## 📐 8. Geometric partitioning: k-d trees

A **k-d tree** (k-dimensional tree) splits space **one dimension at a time** at the median — first `x`, then `y`, then cycling through dimensions.

Example points: `A=[2,3]`, `B=[8,7]`, `C=[4,5]`, `D=[7,2]`, `E=[1,8]`, `F=[6,6]`.

```mermaid
flowchart TD
    F["F [6,6] — split on x"] -->|"x < 6"| C["C [4,5] — split on y"]
    F -->|"x >= 6"| B["B [8,7] — split on y"]
    C --> A["A [2,3]"]
    C --> E["E [1,8]"]
    B --> D["D [7,2]"]
```

### Pruning: when it works vs when it fails

Suppose a split boundary sits at `x = 5`:

| Case | Query `Q` | Current best distance | Can we skip the left side? |
|---|---|---|---|
| **Far from boundary** | `Q.x = 8` (distance `3` from boundary) | `1` | ✅ **Yes (prune!)** — left side is at least `3 > 1` away |
| **Close to boundary** | `Q.x = 5.1` (distance `0.1` from boundary) | `2` | ❌ **No** — a closer point may lie just across `x = 5` |

When pruning fails, we must inspect **both** branches.

## 💥 9. High-dimensional collapse (1,000+ dimensions)

| Dimensions | What happens to a k-d tree |
|---|---|
| **2D** | Query may cross an `x` boundary, but `y` boundaries still prune — manageable |
| **3D** | More boundaries → more chances to lie close → fewer branches pruned |
| **1,000+ D** | Almost every query sits close to many boundaries → cannot prove regions are irrelevant |

Instead of visiting a tiny root-to-leaf path, the search inspects **70%, 80%, 90%+** of the dataset — collapsing back toward **brute-force search**.

## 🏁 10. The central challenge of vector search

```mermaid
flowchart TD
    A[Huge number of vectors] --> B[Big memory + O(N × D) compute]
    B --> C[Classic 1D indexes fail: no total order]
    C --> D[Geometric trees like k-d trees stop pruning at 1,000+ dims]
    D --> E["Goal: search a tiny fraction of vectors while staying close to true nearest neighbors"]
```

This is the exact problem that motivates **approximate nearest-neighbor (ANN)** indexing in modern vector databases.

## ❗ 11. Mistakes to avoid

| Mistake | Fix |
|---|---|
| "MySQL can't store vectors" | It can; the hard part is **fast similarity search** at scale |
| "The vector DB understands meaning" | The **embedding model** captures meaning; the DB retrieves vectors |
| Forgetting metadata next to vectors | Store `ID + Vector + Metadata` so you can filter (`genre`, `year`) |
| Ignoring memory math for float32 | `D × 4 bytes × N` adds up fast (1M × 1,536 ≈ 6 GB raw) |
| Assuming k-d trees work for 1,536-dim embeddings | Pruning collapses in high dimensions → degrades toward brute force |

## 📌 Seven lines to keep

1. Traditional databases *can* store vectors; fast similarity search at scale is the real challenge.
2. Vector search asks for **similarity (top K nearest neighbors)**, not exact equality.
3. A minimal vector store holds **ID + Vector + Metadata**; the embedding model captures meaning, not the DB.
4. Brute-force k-NN is 100% exact, but costs `O(N × D)` compute (10M × 1,536 ≈ 15.36B ops per query).
5. Raw `float32` memory is `D × 4 bytes` per vector (1,536 dims ≈ 6 KB; 1M ≈ 6 GB; 100M ≈ 600 GB).
6. Normal 1D indexes need a single natural order, which multi-dimensional vectors do not have.
7. k-d trees prune well in low dimensions, but in 1,000+ dimensions pruning fails and search falls back toward brute force.
