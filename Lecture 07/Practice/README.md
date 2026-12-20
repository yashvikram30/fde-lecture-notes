# 🎤 Lecture 07: interview questions

Answer out loud, then check.

### Q1. What is a vector embedding?

<details><summary>👀 Check answer</summary>

A learned list of numbers that places an object (word, sentence, image, user...) at a point in a space, so that similar things end up close together. It is a position in a learned space, not the meaning itself.

</details>

### Q2. Vector vs embedding?

<details><summary>👀 Check answer</summary>

A vector is any ordered list of numbers. An embedding is a **learned** representation stored as a vector. Every embedding is a vector; not every vector (for example hand-made `[height, weight, age]`) is an embedding.

</details>

### Q3. Why is exact string matching not enough for search?

<details><summary>👀 Check answer</summary>

It only says same or different. "I forgot my password" and "how do I recover my login" share intent but few words. Embeddings give a similarity score, so related text matches even with different words.

</details>

### Q4. What does a dimension mean? What does 768 dimensions mean?

<details><summary>👀 Check answer</summary>

A dimension is one number slot in the vector. 768 means each item is 768 numbers. It is a property of the embedding model. We cannot picture it, but distances and angles still work.

</details>

### Q5. Euclidean distance vs cosine similarity vs dot product?

<details><summary>👀 Check answer</summary>

Euclidean: straight-line distance (smaller = closer). Cosine: angle only, ignores length (1 = same direction). Dot product: direction and magnitude combined. For normalised vectors, dot product and cosine give the same ranking. Use the metric the embedding model was trained for.

</details>

### Q6. Users `[9, 1]` and `[90, 10]`: similar or not?

<details><summary>👀 Check answer</summary>

Euclidean says far apart; cosine says identical (same 9:1 ratio). Which is right depends on the task: if the pattern of taste matters, cosine.

</details>

### Q7. Why not design the features by hand?

<details><summary>👀 Check answer</summary>

It does not scale: you cannot decide how many features, they depend on the task, and language has endless words, senses and context (`bank`, `Java`). Learning the representation avoids this.

</details>

### Q8. Where do embedding values come from?

<details><summary>👀 Check answer</summary>

They start random and are adjusted by training: predict, measure the loss, nudge the numbers, repeat over huge data. Structure appears because similar contexts need similar representations.

</details>

### Q9. What does "you shall know a word by the company it keeps" mean here?

<details><summary>👀 Check answer</summary>

Words that appear in similar contexts (king and queen: crown, palace, ruled) get similar vectors, because the training task rewards that. No one told the model they are related.

</details>

### Q10. Does each dimension have a human meaning?

<details><summary>👀 Check answer</summary>

Usually not. A concept is spread over many dimensions and each dimension serves many concepts. Like latitude and longitude: no single number means "capital city", the pair places it.

</details>

### Q11. What does "latent" mean?

<details><summary>👀 Check answer</summary>

Hidden and learned rather than defined by hand. Latent space is the space of learned representations.

</details>

### Q12. Why must queries and documents use the same embedding model?

<details><summary>👀 Check answer</summary>

Each model defines its own space (and often its own size). Vectors from two models are not comparable, so the distances would be meaningless.

</details>

### Q13. A search returns a high similarity score for a wrong result. Why?

<details><summary>👀 Check answer</summary>

The score only means "close in this model's space". The model may miss domain terms, the text may be too short or ambiguous, or the metric may not suit the model. Check with real queries, try another model, add keyword search or reranking.

</details>

### Q14. Name five uses of embeddings.

<details><summary>👀 Check answer</summary>

Semantic search, recommendation, clustering, classification, ranking, and retrieval for LLMs (RAG).

</details>

### Q15. A 13B-parameter model has 13 billion dimensions, right?

<details><summary>👀 Check answer</summary>

No. Parameters are all the learned weights. The embedding dimension is how many numbers represent one token, usually 768 to 12,288. The embedding table is one part of the parameters (vocabulary × dimension); the rest are attention and feed-forward layers. The dimension count is a design choice, and what each dimension means is learned, not predefined.

</details>

## 🧩 Scenario

Your help-centre search misses "cancel my plan" when the article says "end your subscription". How do you fix it, and what do you check?

<details><summary>👀 Check answer</summary>

Embed all articles and each query with the same model, then return the nearest vectors by cosine similarity. Check with real queries, compare models, and consider combining with keyword search and a reranker. Re-embed everything if you change the model.

</details>
