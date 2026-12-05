# 🧩 Lecture 02: How LLMs Work (Tokens → Transformers)

> [!IMPORTANT]
> **The whole lecture in one line:** an LLM reads the tokens so far, predicts probabilities for the next token, picks one, appends it and repeats.

| Part | Question it answers | Read time |
|---|---|---|
| [🎲 1. The core loop](#-1-the-core-loop) | What does an LLM do? | 2 min |
| [🔤 2. Tokens](#-2-text--numbers) | How does text become numbers? | 4 min |
| [👀 3. Attention](#-3-attention) | How does context change meaning? | 4 min |
| [🏗️ 4. Transformer to output](#️-4-transformer--next-token) | How is a token scored? | 3 min |
| [🎛️ 5. Picking a token](#️-5-picking-a-token) | Why do answers vary? | 4 min |
| [🔁 6. Revision](#-6-revision) | Do I remember it? | 3 min |

### 🗺️ The map (come back here when lost)

```mermaid
flowchart TD
    A[Text] --> B[Tokens] --> C[Token IDs] --> D[Embeddings + position] --> E[Transformer layers] --> F[Logits] --> G[Softmax: probabilities] --> H[Decoder picks a token]
    H -- append and repeat --> E
```

---

## 🎲 1. The core loop

> **Given everything so far, predict what comes next.**

More context → better guess:

| Text so far | Likely next |
|---|---|
| I drink coffee every ___ | morning, day, evening |
| …every morning before going to ___ | work, office, college, gym |
| I work **remotely**… before going to my ___ | **desk** |

`The capital of India is` → **Delhi** 94%, Punjab 2%, others 4% *(illustrative)*

> [!TIP]
> 🪝 It predicts the next **token**, not the next word.

---

## 🔤 2. Text → numbers

Neural networks only do maths, so text must become numbers.

```
"I love programming" → ["I", "love", "programming"] → [51, 872, 4381]
       text                      tokens                  token IDs
```

> [!CAUTION]
> **A token ID has no meaning.** It is a roll number. `car = 4` is not "bigger" than `cat = 1`.

### What is a token?

A word, part of a word, punctuation, a symbol or another common fragment.

| Option | Problem |
|---|---|
| Whole words | Huge vocabulary; new names and terms keep appearing |
| Single characters | Sequences become very long |
| ✅ **Pieces in between** | `unbelievable` → `un + believ + able` |

- Different tokenizer → possibly different tokens
- "1 token ≈ 4 characters" is a rough English estimate, not a definition
- 💰 APIs charge by **tokens**, not words

### Position

`Dog bites man` ≠ `Man bites dog`, so the model needs **what the token is + where it is**.

### Embeddings: meaning as a vector

`king → [0.41, -0.82, 1.34, 0.15, …]`

Teaching picture only. Real dimensions have no readable names:

| Word | Royalty | Food | Living | Tech |
|---|---|---|---|---|
| King | 0.95 | 0.01 | 0.90 | 0.02 |
| Queen | 0.96 | 0.01 | 0.90 | 0.02 |
| Banana | 0.00 | 0.99 | 0.20 | 0.00 |
| Laptop | 0.00 | 0.00 | 0.00 | 0.98 |

**ID = which token. Embedding = learned representation of it.**

---

## 👀 3. Attention

**The problem:** *money at the **bank*** vs *the **bank** of the river*. The starting embedding is similar, so context must change it.

> Each token asks: **which tokens matter to me, and how much?**

Change one word and the link changes:

- The animal didn't cross the street because **it** was too **tired** → it = animal
- The animal didn't cross the street because **it** was too **wide** → it = street

### 🔑 Query, Key, Value

Think of searching for "best Java course".

| | Asks | Search analogy |
|---|---|---|
| **Query** | What am I looking for? | Your search text |
| **Key** | What do I contain? | Page descriptions |
| **Value** | What can I contribute? | Page content |

Every token gets all three. They are vectors, not English questions.

### The 3 steps (for the token "it")

```mermaid
flowchart LR
    A["1. Compare Query(it) with each Key"] --> B["2. Turn scores into weights"] --> C["3. Weighted mix of Values"]
```

`new "it" ≈ 0.60·V(animal) + 0.20·V(street) + 0.05·V(cross) + …`

It is **self**-attention because tokens attend to tokens in the **same** sequence.

> [!NOTE]
> ➕ **Beyond the lecture:** in GPT-style models a token attends only to itself and **earlier** tokens. So "it" cannot see the later word "tired"; that link is picked up at later positions.

---

## 🏗️ 4. Transformer → next token

> [!WARNING]
> **Transformer ≠ attention.** Attention is one component inside each Transformer block.

- Blocks are **stacked**: block 1 → 2 → … → N
- Each layer refines every token's vector, like photo-editing passes
- `server ↔ memory` becomes "deployment failed because the server lacked resources"

### Scoring the vocabulary

The final position's vector is turned into **one score per token in the vocabulary** (say 100,000).

| Token | Logit (raw score) | → Softmax → | Probability |
|---|---|---|---|
| Delhi | 12.8 | | high |
| Mumbai | 8.1 | | low |
| banana | -4.1 | | near zero |

*(illustrative)*

> 🪝 **Logits** = raw scores. **Softmax** = turns them into probabilities that add to 100%.

### Autoregressive generation

`prompt → predict → append → predict → append → …`

- **Auto:** its own output becomes input
- **Regressive:** each step depends on what came before
- 📡 This is why chat apps can **stream** text

---

## 🎛️ 5. Picking a token

**Model** gives probabilities. **Decoder** chooses. These are separate stages.

| Strategy | How | Feel |
|---|---|---|
| **Greedy** | Always take the top token | Predictable, can repeat |
| **Sampling** | Weighted lottery: 40% = 40 tickets of 100 | Varied; same prompt can differ |

### 🌡️ Temperature

`adjusted logit = logit ÷ T`, then softmax.

Logits 5, 4, 3, 2, 1 *(percentages worked out for these notes, rounded)*:

| Token | T = 0.5 | T = 1 | T = 2 |
|---|---|---|---|
| Python | 86% | 64% | 43% |
| Java | 12% | 23% | 26% |
| JavaScript | 2% | 9% | 16% |
| C++ | <1% | 3% | 10% |
| Rust | <1% | 1% | 6% |

> [!TIP]
> 🪝 **Low T sharpens. High T flattens.**

- Low: consistent, less varied
- High: more variety, also more mistakes and nonsense

---

## 🔁 6. Revision

### 🧵 Memory chain

**Tokenize → ID → Embed → Position → Attend → Stack → Logits → Softmax → Pick → Repeat**

### 📌 Five lines to keep

1. LLMs predict **tokens**, not words.
2. An **ID** identifies; an **embedding** represents.
3. **Query** matches **Keys**, then mixes **Values**.
4. The **model** scores; the **decoder** picks.
5. **Temperature** changes randomness, not knowledge.

### 🧪 Test yourself

<details><summary><b>Q1.</b> Why not one token per word?</summary><br>The vocabulary would be huge and new words keep appearing.</details>

<details><summary><b>Q2.</b> Why is a token ID not enough?</summary><br>It is only a label. The embedding carries the learned representation.</details>

<details><summary><b>Q3.</b> What do Q, K and V do?</summary><br>Query is compared with Keys to get weights; the weights mix the Values.</details>

<details><summary><b>Q4.</b> Logits vs probabilities?</summary><br>Logits are raw scores. Softmax turns them into probabilities.</details>

<details><summary><b>Q5.</b> You want consistent answers. Raise or lower temperature?</summary><br>Lower it.</details>

> [!TIP]
> 📅 Retake tomorrow, in 3 days and in 7 days.
