# 🎬 Lecture 08: Vector embeddings project (movie recommendation)

> [!IMPORTANT]
> **The whole lecture in one line:** you don't need a generative LLM to recommend movies from your own catalog — **precompute embeddings once**, then run **Represent → Store → Compare → Rank**.

🎤 **Test yourself:** [interview questions](Practice/README.md)  
💻 **Run it:** [Python demo](code/README.md)

## 🔁 1. Quick recap: meaning as coordinates

Consider three movie descriptions:

| Movie | Description |
|---|---|
| **A** | "An astronaut is stranded on Mars." |
| **B** | "A man must survive alone on another planet." |
| **C** | "A detective investigates a murder in London." |

**A and B share almost no words**, yet humans immediately see `A ≈ B` and `A ≠ C`. To let maths compare them:

```mermaid
flowchart LR
    L[Language] --> N[Numerical Representation] --> M[Mathematics]
```

An embedding model turns text into a vector like `[0.014, -0.031, 0.087, ...]`. Individual dimensions do **not** mean `[space, survival, romance]` — meaning is spread across the whole vector. What matters is the geometry: **similar meaning → closer vectors**.

## 🤖 2. Embedding model vs generative LLM

Both can use Transformers, tokenizers and token IDs, so they look similar on the inside — but they solve **different jobs**.

| | Generative LLM | Embedding model |
|---|---|---|
| **Goal** | Predict the next token | Represent the whole input |
| **Input** | `"The astronaut opened the..."` | `"The astronaut opened the airlock."` |
| **Output** | **Text** (sequential tokens) | **Fixed-size vector** (`[-0.024, 0.182, ...]`) |
| **Asked "Capital of India?"** | `"New Delhi"` | `[0.023, -0.193, 0.082, ...]` |

> [!TIP]
> **The embedding model represents information. The generative LLM generates information.**

## 🤔 3. Why not just use an LLM for recommendations?

An LLM *can* answer *"I loved Interstellar — recommend three similar movies"* with Arrival, The Martian and Gravity. The real question is **generic knowledge** vs **searching my own data**.

| Generic recommendation | Own catalog (`CoderArmyFlix`: 7,328 movies) |
|---|---|
| Popular movies the LLM saw in training | New, regional, indie, internal, post-cutoff movies |
| Open-ended answer | Must recommend **only from our catalog** |

### Why the naive LLM approach breaks

Stuffing all 7,328 movies into every prompt creates four problems:

| Problem | What goes wrong |
|---|---|
| **1. Context size** | Works for 10 movies; breaks for 10,000 movies, 100,000 products or 5M docs |
| **2. Repeated work** | 1M users × unchanged catalog = re-processing the same catalog 1M times |
| **3. No generation needed** | We need **scores and a sorted list** (ranking), not paragraphs |
| **4. Cost and latency** | Generative LLMs write token by token; embeddings + local maths skip generation |

## ⚡ 4. First principles: precomputation

Ask: **which part changes frequently?**

| Data | Changes often? | Strategy |
|---|---|---|
| **Movie descriptions** | Rarely | Embed **once** and store (**precomputation**) |
| **User search query** | Every search | Embed **at query time**, compare with stored vectors |

```mermaid
flowchart LR
    D[Movie description] --> E1[Embedding model] --> S[Save movie vector]
    Q[User query] --> E2[Embedding model] --> C[Math comparison]
    S --> C --> R[Top K matches]
```

> [!TIP]
> **Think like an engineer:** don't ask *"which AI model is smartest?"* Ask *"what operation does my problem actually require?"* Summarise or draft → generation. Find closest items in my data → embeddings + similarity.

## 🔗 5. Combining embeddings and LLMs

You can still use both — let each do what it is best at:

```mermaid
flowchart LR
    Q[User query] --> E[Embedding search] --> R["Top matches (The Martian, Gravity, Interstellar)"]
    R --> L[LLM] --> T[Natural-language reply]
```

| Layer | Job |
|---|---|
| **Embedding model** | **Search** (retrieve relevant items) |
| **LLM** | **Generation** (explain or answer naturally) |

This exact split is the foundation of **RAG (Retrieval-Augmented Generation)**.

## 🎥 6. Our project: two features, one engine

Each movie stores `title`, `description` and its precomputed `embedding`.

### Feature 1 — Semantic movie search

The user forgets the title and searches: *"I want something about a person trying to stay alive far away from Earth."* Keyword search struggles; semantic search matches *stranded astronaut on Mars*.

```mermaid
flowchart LR
    Q[User query] --> E[Embed query] --> C[Cosine similarity vs all movies] --> S[Sort] --> K[Top K]
```

### Feature 2 — Similar movie recommendation

The user already clicked **Interstellar**. It already has a vector, so **no new embedding call is needed** — compare it against every other movie (skipping itself).

```mermaid
flowchart LR
    M[Interstellar vector] --> C[Cosine similarity vs other movies] --> S[Sort] --> K[Top K]
```

### The key insight

| Feature | Comparison |
|---|---|
| **Semantic search** | `Query Vector` vs `Movie Vectors` |
| **Movie recommendation** | `Movie Vector` vs `Movie Vectors` |

Only the **source vector** changes. One similarity engine powers both features.

## 👥 7. What we built vs what we didn't

| Content-based (this project) | Collaborative filtering (not built here) |
|---|---|
| Uses **movie content** (description → embedding) | Uses **user behaviour** ("users who watched X also watched Y") |
| Works for new items with no views yet | Needs watch history across users |

Real production recommenders combine **many signals**: content, watch history, ratings, clicks, other users' behaviour, freshness, popularity and business rules. This demo isolates **embedding similarity** on purpose so the core mechanism is clear.

## 🧭 8. Core mental model: 4 steps

```mermaid
flowchart LR
    R["1. REPRESENT (Text → Vector)"] --> S["2. STORE (Save vectors)"] --> C["3. COMPARE (Cosine similarity)"] --> K["4. RANK (Sort & take top K)"]
```

| Step | What happens |
|---|---|
| **Represent** | Convert each description (or query) into a vector with the embedding model |
| **Store** | Save the vectors (`List<Movie>` for a tiny demo; specialised storage at scale) |
| **Compare** | Score how close the source vector is to every other vector |
| **Rank** | Sort descending and return the top `K` |

The exact same pattern powers **products, documents, news articles, courses, jobs, images, support tickets, knowledge bases and code**.

## ❗ 9. Mistakes to avoid

| Mistake | Fix |
|---|---|
| Treating an embedding model as a chatbot | It outputs coordinates, not answers |
| Sending the entire catalog to an LLM per query | Precompute embeddings for stable data once |
| Building separate pipelines for search and recommendations | Both are `source vector vs stored vectors` |
| Recommending the selected movie to itself | Filter out the source movie by title/ID before taking top K |
| Confusing content-based similarity with Netflix's full engine | Production combines content with user behaviour and business rules |

## 📌 Seven lines to keep

1. An embedding model converts meaning into a fixed-size vector; a generative LLM predicts the next token.
2. You cannot ask an embedding model to answer questions in text — it only represents.
3. For your own catalog, stuffing all items into an LLM fails on context size, repeated work, cost and latency.
4. Precompute embeddings once for stable data; embed only the changing query at runtime.
5. Semantic search (`query vs items`) and recommendation (`item vs items`) use the exact same engine.
6. Content-based similarity compares descriptions; collaborative filtering uses user behaviour.
7. The whole architecture reduces to **REPRESENT → STORE → COMPARE → RANK**.
