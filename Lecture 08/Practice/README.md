# 🎤 Lecture 08: interview questions

Answer out loud, then check.

### Q1. How does an embedding model differ from a generative LLM?

<details><summary>👀 Check answer</summary>

Both can use Transformers and tokenizers, but their objectives differ. A generative LLM predicts the next token and outputs **text**. An embedding model produces a **fixed-size numerical vector** representing the input's meaning.

</details>

### Q2. If you send "What is the capital of India?" to an embedding model, what do you get back?

<details><summary>👀 Check answer</summary>

Not `"New Delhi"`. You get a vector of floating-point numbers (e.g. `[0.023, -0.193, ...]`). The embedding model represents information; it does not generate answers.

</details>

### Q3. When is a generative LLM fine for movie recommendations, and when is it the wrong tool?

<details><summary>👀 Check answer</summary>

For generic requests about well-known movies (*"movies like Interstellar"*), an LLM can work using its training knowledge. When you must recommend **only from your own catalog** (new, regional, indie, internal, or post-cutoff items), an LLM alone cannot be relied on.

</details>

### Q4. Why does pasting your entire catalog into an LLM prompt fail in production?

<details><summary>👀 Check answer</summary>

Four reasons: **context size** explodes past small catalogs, **repeated work** re-processes the same unchanged catalog for every user, **generation isn't needed** (it's a ranking problem, not essay writing), and **cost/latency** are much higher than vector comparison.

</details>

### Q5. What is precomputation, and why does it matter here?

<details><summary>👀 Check answer</summary>

Calculating an expensive value once for data that rarely changes and reusing it. Movie descriptions are stable, so we embed each description **once** and store it. Only the changing user query is embedded at search time.

</details>

### Q6. Can embeddings and LLMs be used together?

<details><summary>👀 Check answer</summary>

Yes. Use the **embedding model for search** (retrieve the top matching items) and the **LLM for generation** (write a natural-language explanation using those retrieved items). That split is the foundation of RAG.

</details>

### Q7. How do semantic search and "similar movies" differ in architecture?

<details><summary>👀 Check answer</summary>

Hardly at all. Search compares `query vector vs movie vectors` (one embedding call at runtime). Recommendation compares `existing movie vector vs other movie vectors` (zero embedding calls if stored, just skip the movie itself). Both share the same compare-and-rank engine.

</details>

### Q8. What are the 4 core steps of an embedding-powered search/recommendation system?

<details><summary>👀 Check answer</summary>

**Represent** (text → vector), **Store** (save vectors), **Compare** (calculate similarity, e.g. cosine), and **Rank** (sort descending and return the top K).

</details>

### Q9. What happens if you forget to filter out the source movie in "Show similar movies"?

<details><summary>👀 Check answer</summary>

A movie has cosine similarity `1.0` with itself, so it always comes back as the #1 recommendation for itself.

</details>

### Q10. Content-based recommendation vs collaborative filtering?

<details><summary>👀 Check answer</summary>

Content-based compares **item descriptions/attributes** (what this project builds). Collaborative filtering uses **user behaviour** (*"users who watched X also watched Y"*). Content-based works for new items with no views yet; collaborative filtering needs interaction history.

</details>

### Q11. What signals would a real Netflix-scale recommender add beyond description embeddings?

<details><summary>👀 Check answer</summary>

Watch history, ratings, clicks, other users' behaviour, freshness, popularity and business rules. Description embeddings are just one signal.

</details>

### Q12. Do you need a generative LLM to compute similarity scores?

<details><summary>👀 Check answer</summary>

No. Once vectors are computed, similarity and ranking are pure maths (cosine similarity + sorting) done locally or in a vector store.

</details>

### Q13. Name five domains outside movies where `REPRESENT → STORE → COMPARE → RANK` applies.

<details><summary>👀 Check answer</summary>

E-commerce products, documents/knowledge bases, news articles, courses, jobs, images, support tickets and code search.

</details>

## 🧩 Scenario

You're building "Search" and "Similar Products" for an internal e-commerce catalog of **50,000 products**, with ~100 new products added daily. How do you design it?

<details><summary>👀 Check answer</summary>

Don't send 50,000 products to an LLM per query. **Precompute** embeddings once for all 50,000 products and embed only the ~100 new products daily when they're added. At query time, embed the user's search with the **same embedding model**, compute cosine similarity against stored product vectors, sort and return top K. For "Similar Products", reuse the clicked product's stored vector, skip itself and rank the rest. Optionally pass the top K results to an LLM only if you want a natural-language summary. (And as the catalog grows further into millions, move from an in-memory list to a vector database — Lecture 09.)

</details>
