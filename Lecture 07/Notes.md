# 🧭 Lecture 07: Vector embeddings

> [!IMPORTANT]
> **The whole lecture in one line:** a computer cannot work with meaning, so we turn things into lists of numbers placed in a space where **closeness means similarity**. The numbers are learned by training, not designed by hand.

🎤 **Test yourself:** [interview questions](Practice/README.md)  
💻 **Run it:** [Python demo](code/README.md)

## 🧠 1. Storing a word is not understanding it

A computer can store `B a t m a n` perfectly and still know nothing about Gotham, Bruce Wayne or superheroes.

> **Representing symbols is not the same as representing meaning.**

## ⚖️ 2. Identity vs meaning

| Question | Exact matching says |
|---|---|
| `"Batman" == "Batman"` | true |
| `"Batman" == "Superman"` | false (but they are related) |
| "I forgot my password" vs "How do I recover my login?" | different (but same intent) |

Exact matching answers **same or different**. We need **how similar**. So the problem becomes: *how do we turn meaning into something maths can work on?*

## 🔢 3. Why numbers

Models and algorithms work on numbers: distance, angles, probabilities, matrices. You cannot do much maths on `Pizza`. The aim: turn **words, sentences, documents, movies, users, songs, images, products** into numbers that capture relationships. A random number per item does not work, because it carries no relationship.

## 1️⃣ 4. First attempt: one number per thing

Give each movie an **action score**.

| Movie | Action |
|---|---|
| Avengers | 10 |
| Batman | 9 |
| Interstellar | 6 |
| Titanic | 2 |
| Hera Pheri | 1 |

Distance is now meaningful: |9 − 10| = 1 but |9 − 2| = 7, so Batman is closer to Avengers than to Titanic. Every movie has a **position on a line**.

**Limit:** one number captures one property. Titanic (romance) and Hera Pheri (comedy) could both score about 2 and look "similar".

## ➕ 5. Many numbers: a vector

Add a second property, comedy:

| Movie | Action | Comedy |
|---|---|---|
| Batman | 9 | 1 |
| Avengers | 10 | 7 |
| Titanic | 2 | 1 |
| Hera Pheri | 2 | 10 |

> A **vector** is an **ordered** list of numbers that represents something.

| Term | Meaning |
|---|---|
| **Dimension** | One slot in the vector. `[9, 1]` has 2 dimensions |
| **Order matters** | `[9, 2]` (action, comedy) means something different from `[2, 9]` |
| **Vector space** | The space where all these vectors live |
| **High dimensions** | 768 or 1536 dimensions are hard for humans to picture, not hard for computers |

The shift: from **true or false** to **continuous similarity** (0.92, 0.71, 0.22). That is the base of vector search.

## 📏 6. Three ways to compare vectors

| Metric | Idea | Use when |
|---|---|---|
| **Euclidean distance** | Straight-line distance. Smaller is closer | Size and position both matter |
| **Cosine similarity** | Angle between vectors. 1 = same direction, 0 = unrelated, −1 = opposite | Pattern matters more than size |
| **Dot product** | Direction **and** magnitude together | Strength matters too (also faster, common with normalised vectors) |

Example: User A = `[9, 1]`, User B = `[90, 10]`. Euclidean says far apart, but both like action 9 to 1. **Cosine says identical.**

> [!WARNING]
> **Bad representation → bad similarity.** Using `[letters in title, release month]`, the maths still runs and Batman may land near Titanic. Distance is not magic: the **representation** does the work.

## 🛠️ 7. Hand-made features do not scale

Choosing the dimensions yourself is **feature engineering**. It breaks down:

| Problem | Why |
|---|---|
| **How many features?** | Interstellar could need thousands (space, family, time, sacrifice, hope...). People disagree |
| **Depends on the task** | Recommendations need genre and tone; box office needs budget; parental controls need violence |
| **Language is too big** | `king`, `apple`, `Java` (language, island or coffee?) each need their own features |
| **Context changes meaning** | `bank` in "deposit at the bank" vs "river bank" |

So we stop asking *"which dimensions should I design?"* and ask *"what task should the machine learn?"*

## 🎯 8. What an embedding is

We want `Batman ≈ Superman`, `dog ≈ puppy`, `king ≈ queen`, and **not** `Batman ≈ banana`. We do not care what each single number means. We care that **the whole space behaves sensibly**.

> An **embedding** is a **learned** vector. It is a position in a space where relationships in meaning become relationships in geometry.

| Vector | Embedding |
|---|---|
| Any ordered list of numbers | A **learned** representation stored as a vector |
| `[height, weight, age]` (a feature vector) | `[0.23, −0.81, 0.47, ...]` from a trained model |

**Every embedding is a vector. Not every vector is an embedding.**

## 🎓 9. Where do the numbers come from?

They start **random** and meaningful structure appears **during training**.

```mermaid
flowchart LR
    R[Random vectors] --> P[Predict]
    P --> L[Compare with the right answer, get the loss]
    L --> A[Adjust the numbers a little]
    A --> P
```

Before training, `king` may sit closer to `banana` than to `queen`. That is fine. Training has not happened yet.

## 🪢 10. Meaning from context

> "You shall know a word by the company it keeps."

`The king wears a crown` / `The queen wears a crown` / `The king lives in a palace` / `The queen lives in a palace`. King and queen appear in the **same surroundings**. `banana` and `apple` share different surroundings (`I ate a ...`, `a fruit`).

**Toy objective:** given one word, **predict its neighbours**. If king and queen must predict similar neighbours, the easiest way is to make their vectors **similar**. Nobody ever typed "king is like queen".

```
RANDOM SPACE            →  training  →   LEARNED SPACE
king      banana                         king ● ● queen
   dog        apple                      dog  ● ● cat
queen   cat                              banana ● ● apple
```

## 📖 11. The embedding table

A table with one row per word. It holds **model parameters**.

| Word | d1 | d2 | d3 |
|---|---|---|---|
| king | 0.21 | −0.71 | 0.45 |
| queen | 0.19 | −0.68 | 0.49 |
| dog | −0.51 | 0.22 | 0.78 |
| banana | 0.89 | 0.54 | −0.13 |

Getting a word's row is called an **embedding lookup**. Random at first, useful after training.

## 🧩 12. Do dimensions have meanings?

Usually **no**. Don't expect "dimension 1 = royalty". A concept is spread over many dimensions, and each dimension helps with many concepts.

> [!TIP]
> **Map analogy:** Delhi = `[28.61, 77.20]`. Neither number alone means "capital", but together they place Delhi correctly relative to everywhere else.

These hidden, learned factors are called **latent** (hidden, not specified by hand), hence **latent space**.

## 🔍 12b. Parameters are not dimensions

> [!WARNING]
> A common mix-up: "a 13B model has 13 billion dimensions." **No.**

| Term | Meaning | Typical size |
|---|---|---|
| **Parameters** | Every learned weight in the model | Billions (13B) |
| **Embedding dimension** | Numbers in **one token's** vector | 768 to 12,288 |
| **Vocabulary** | Number of distinct tokens | About 30,000 to 200,000 |

- The embedding table is **one block** of the parameters. Its size is `vocabulary × dimension`, for example 50,000 × 4,096 ≈ 200 million weights.
- The other billions of parameters are the attention and feed-forward layers.
- A token is **not** compared with every other token while its embedding is made. Training moves related tokens close together. Similarity is measured **afterwards** with cosine or distance.
- The dimension count is chosen by the designers. What each dimension **means** is not: it is learned and hidden (latent).
- LLMs embed **tokens** (word pieces), not whole words.

### What parameters are

**Parameters** (also called **weights**) are **all the numbers a model learns**. Training adjusts them to lower the loss. A "13B" model has 13 billion of them.

| Part of the model | What its parameters do |
|---|---|
| **Embedding table** | Hold each token's vector (`vocabulary × dimension`) |
| **Attention layers** | Decide which tokens in the context matter to each other |
| **Feed-forward layers** | Transform each token's representation |
| **Output layer** | Turn the final vector into next-token probabilities |

Embeddings **are** parameters, but only a small share. Most sit in the attention and feed-forward layers.

> [!TIP]
> **Mixing desk analogy:** parameters are all the dials on the desk. One token's embedding is one row of dials. The dimension is how many dials are in that row.

## ⚙️ 13. Why this helps a neural network

To finish "The king lives in the ...", the answer is like the one for queen. If `king ≈ queen`, what the network learned for one **carries over** to the other. Similar inputs should produce similar behaviour.

## 🌍 14. Almost anything can be embedded

```mermaid
flowchart LR
    W[Word] --> V
    S[Sentence] --> V
    D[Document] --> V
    M[Movie / Song / Product] --> V
    U[User] --> V
    I[Image] --> V[Vector]
```

An embedding model is a **function**: text in, vector out.

| Model output | Notation |
|---|---|
| 768 numbers | f(text) → ℝ⁷⁶⁸ |
| 1536 numbers | f(text) → ℝ¹⁵³⁶ |

The size is a design choice of that model. **Always use the same model for stored items and for the query**, or the spaces do not match.

## 🚀 15. What embeddings unlock

| Task | How |
|---|---|
| Similarity search | Embed the query, find the nearest vectors |
| Recommendation | Match user vector to item vectors |
| Clustering | Group close vectors |
| Classification, ranking | Vectors as inputs |
| **Retrieval for LLMs (RAG)** | Find relevant text to put in the prompt |

This is the bridge: **human concept → vector → maths → application**.

## 🗺️ 16. The whole journey

```mermaid
flowchart TD
    A[Batman: the computer only has symbols] --> B[Need numbers]
    B --> C["Hand-made vector [action 9, romance 2, dark 9]"]
    C --> D[Does not scale]
    D --> E[Let a model learn the space]
    E --> F[Objective + data + gradient descent]
    F --> G["Learned vector [0.23, -0.81, 0.47, ...]"]
    G --> H[Embedding]
```

## ❗ 17. Mistakes to avoid

| Mistake | Fix |
|---|---|
| "Embedding = the meaning" | It is a **position** in a learned space |
| Reading each dimension as a feature | Meaning is spread across dimensions |
| Mixing two embedding models | Same model for documents and queries |
| One metric everywhere | Match the metric to how the model was trained |
| Trusting similarity blindly | A high score only means "close in this space", check results |

## 📌 Seven lines to keep

1. Computers store symbols; to use meaning we need numbers.
2. A vector is an ordered list of numbers; each slot is a dimension.
3. Close vectors mean similar things, **if** the space is built well.
4. Euclidean = distance, cosine = direction, dot product = both.
5. Hand-made features do not scale to language or most real data.
6. An embedding is a **learned** vector, trained from context on a task.
7. An embedding is a position in a space where meaning becomes geometry.
