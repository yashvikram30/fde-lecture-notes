# ⚡ Lecture 10: Vector databases & ANN algorithms (IVF, HNSW, PQ)

> [!IMPORTANT]
> **The whole lecture in one line:** exact search is too slow at scale, so vector databases trade a tiny bit of recall for massive speed using **IVF** (divide into regions), **HNSW** (navigate a graph), and **PQ** (compress vectors) — plus **metadata filtering** for real queries.

🎤 **Test yourself:** [interview questions](Practice/README.md)

## 🎯 1. Exact k-NN vs ANN (Approximate Nearest Neighbor)

With `N = 10,000,000` vectors and `D = 1,536` dimensions, exact brute-force search takes roughly **15 billion+ dimension-level operations for one query**.

Standing in **Delhi** looking for the nearest coffee shop, you don't measure your distance to every shop in Mumbai, Bangalore and Chennai — you eliminate irrelevant regions first.

| Exact Search (k-NN) | Approximate Search (ANN) |
|---|---|
| Checks **every** vector | Avoids considering most vectors |
| 100% mathematically exact | Very high accuracy, far faster |
| Cost grows linearly with `N` | Scales to millions / billions |

> [!TIP]
> **What ANN actually approximates:** ANN does *not* compute distances wrong. It narrows 10,000,000 candidates down to ~10,000 promising ones, then runs exact math on those. It misses a neighbor only when **that vector was never examined**.

### Measuring accuracy: `Recall@K`

Suppose exact search returns 10 true neighbors `A..J`, and ANN returns `A..H, X, Y` (8 correct):

```text
Recall@K = (True nearest neighbors recovered) / K
Recall@10 = 8 / 10 = 0.8 = 80%
```

Every ANN algorithm exposes knobs controlling the central trade-off: **`Speed ↔ Recall`**.

## 🧩 2. Part 1 — IVF (Inverted File Index)

**Core idea:** *divide the vector space into regions, then search only the promising regions.*

```mermaid
flowchart LR
    V["1M vectors"] --> C["Group into 1,000 clusters"] --> CE["Compute centroids (rough addresses)"] --> S["Query checks centroids → searches top lists"]
```

- **Index build (offline):** group vectors into regions, compute each region's **centroid** (average center point), and store an **inverted list** mapping `Centroid → [V3, V9, V81, ...]`.
- **Miniature 2D example:** Romance (`Titanic`, `Notebook`, `La La Land` → `C1`), Space (`Interstellar`, `Gravity`, `The Martian` → `C2`), Superhero (`Avengers`, `Iron Man`, `Thor` → `C3`). For query `Q = [7.7, 7.5]`, `C2` is closest → search only List 2!

### The boundary problem & `probes` (`nprobe`)

Vector space has **no real walls**. If `Q` sits just inside Cluster A while the true nearest neighbor sits just across the border in Cluster B, searching only 1 cluster misses it.

| Setting | Effect |
|---|---|
| **Few probes** (e.g. `1`) | Fastest, higher chance of missing boundary neighbors |
| **More probes** (e.g. `5`, `20`) | Higher recall, more vectors inspected |

**Scale math:** 1,000,000 vectors ÷ 1,000 balanced lists ≈ **1,000 vectors/list**. Searching `5` promising lists checks **~5,000 candidates** instead of 1,000,000!

## 🕸️ 3. Part 2 — HNSW (Hierarchical Navigable Small World)

**Core idea:** *connect nearby vectors into a graph so search becomes **navigation** instead of scanning.*

### Why a flat graph isn't enough — the road analogy

In a huge flat graph (`A-B-C-...-Z`), stepping locally from `A` to `Z` takes too many hops. Travelling far in real life uses **local street → main road → highway → main road → local street**.

```mermaid
flowchart TD
    L3["Layer 3: A ---------- M ---------- Z  (few nodes, huge jumps)"] --> L2["Layer 2: A ---- F ---- M ---- S ---- Z  (medium jumps)"]
    L2 --> L1["Layer 1: A - C - F - H - M - P - S - Z  (finer detail)"]
    L1 --> L0["Layer 0: ALL vectors  (local precision search)"]
```

- **Querying HNSW:** enter at the top layer, make large jumps (`A → M`), descend (`M → S`), descend (`S → V`), and finish locally at Layer 0 (`V → W → X`).
- **Probabilistic hierarchy:** every vector lives on Layer 0; progressively fewer appear on higher layers.
- **Not pure greedy:** following only the single best neighbor can trap you in a local pocket. Real HNSW tracks **multiple promising candidates** while exploring.
- **Why not connect every node to every node?** 1M × 1M edges destroys scalability. The parameter **`M`** limits how many connections each node maintains.

> [!WARNING]
> **HNSW does NOT understand meaning.** The **embedding model** creates the geometry; HNSW only sees vectors and `distance(A, B)` to navigate it fast.

### Trade-offs: build time, memory & `IVF vs HNSW`

| | IVF (Inverted File) | HNSW (Graph) |
|---|---|---|
| **Strategy** | Divide space into **clusters** | **Navigate** multi-layer graph |
| **Main tuning knob** | Number of probes (`nprobe`) | Connections `M` + exploration candidates |
| **Memory usage** | Lower (vectors + cluster lists) | **Higher** (vectors + graph edges + layers) |
| **Query speed / recall** | Fast; strong with tuning | Often fastest & highest recall |

## 🗜️ 4. Part 3 — Vector compression & Product Quantization (PQ)

For **100M vectors × 1,536 dims** in `float32` (4 bytes/number):
- `1,536 × 4 = 6,144 bytes ≈ 6 KB/vector` → **`~614 GB`** raw *(before IDs, metadata, HNSW edges, replicas!)*.

### Simple quantization

| Precision | Bytes per value | 1,536-dim vector | Reduction |
|---|---|---|---|
| `float32` | 4 bytes | 6,144 bytes | 1× (baseline) |
| `float16` | 2 bytes | 3,072 bytes | **~2× smaller** |
| `1 byte` (`int8`) | 1 byte | 1,536 bytes | **~4× smaller** |

### Product Quantization (PQ) — step by step

1. **Split** a large vector into smaller **sub-vectors** (`8D → 4 chunks × 2D`).
2. **Cluster** matching sub-vectors across the dataset to learn representative **centroids / codewords**.
3. Group all centroids into a **codebook**.
4. **Replace** each floating-point chunk with its **centroid integer ID** (e.g. `[17, 203, 81, 6]`).

**Why 256 centroids?** `256 = 2⁸` → **8 bits = 1 byte** per chunk!

**Worked 1,536-dim example:**
- Split `1,536D` into **`96` sub-vectors** (`16D` each).
- Each chunk maps to 1 of 256 centroids (**1 byte**).
- Total encoded vector = **`96 bytes`** vs **`6,144 bytes`** = **`64× compression`**!

> [!CAUTION]
> **PQ is lossy compression.** `[0.217, 0.794]` becomes centroid `[0.200, 0.810]`. You trade numerical precision for massive storage savings.

## 🏗️ 5. Part 4 — The 5 layers of a real vector database

| Layer | Purpose | Example |
|---|---|---|
| **1. Original data** | Application record | `ID: 101, Title: Interstellar, Genre: Sci-Fi, Year: 2014` |
| **2. Vector** | Semantic representation | `[0.21, -0.45, 0.81, ...]` |
| **3. Similarity metric** | Defines closeness | Cosine, Dot Product, Euclidean (L2) |
| **4. ANN index** | Fast candidate search | `HNSW`, `IVF / IVFFlat` |
| **5. Metadata filtering** | Structured constraints | `language = Hindi AND genre = Comedy AND year >= 2020` |

### Dedicated vector DBs vs `pgvector`

- **Dedicated:** Pinecone, Qdrant, Weaviate (built around vector indexing & filtering).
- **Relational extension (`pgvector` in PostgreSQL):** keep SQL tables, joins and vectors in one DB:

```sql
CREATE TABLE movies (
  id BIGSERIAL PRIMARY KEY,
  title TEXT,
  embedding VECTOR(1536)
);

SELECT * FROM movies
ORDER BY embedding <=> :queryVector
LIMIT 10;
```

## ❗ 6. Mistakes to avoid

| Mistake | Fix |
|---|---|
| Thinking ANN calculates wrong distances | It skips candidates; missed vectors were never compared |
| Searching only 1 IVF cluster | Use multiple probes to handle boundary queries |
| Assuming HNSW understands semantics | Embedding model makes meaning; HNSW navigates geometry |
| Ignoring HNSW graph memory | Edges + layers add big RAM overhead on top of raw vectors |
| Forgetting metadata filtering | Real apps need `WHERE` constraints alongside nearest neighbors |

## 📌 Seven lines to keep

1. Exact k-NN checks every vector; **ANN** skips most vectors to trade a little recall for huge speed.
2. **`Recall@K`** measures how many true top-K neighbors ANN recovered; tuning trades **speed ↔ recall**.
3. **IVF** divides space into centroid clusters and searches the closest `nprobe` lists.
4. Searching only 1 cluster hits the **boundary problem** — probing more clusters lifts recall.
5. **HNSW** navigates a multi-layer proximity graph (high layers = highways, Layer 0 = all vectors).
6. **Product Quantization (PQ)** splits vectors into chunks and stores 1-byte codebook IDs (e.g. **64× smaller**).
7. A practical vector DB combines **data + vectors + similarity metric + ANN index + metadata filtering**.
