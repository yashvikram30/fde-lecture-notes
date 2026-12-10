# 🏋️ Transformer → next token

⏱️ About 7 min. **Answer out loud or on paper before opening anything.**

## 🔥 Warm-up: brain dump

Without looking at the notes: draw the path from embeddings to a chosen token.

## ⚡ Round 1: quick recall

**Q1.** Is a Transformer the same as attention?

<details><summary>👀 Check answer</summary>

No. Attention is one component inside each Transformer block.

</details>

**Q2.** Why stack many layers?

<details><summary>👀 Check answer</summary>

Each layer refines the representations, building richer relationships.

</details>

**Q3.** What are logits?

<details><summary>👀 Check answer</summary>

Raw scores, one per token in the vocabulary.

</details>

**Q4.** What does softmax do?

<details><summary>👀 Check answer</summary>

Turns logits into probabilities that add to 100%.

</details>

**Q5.** Why can a chat app stream its answer?

<details><summary>👀 Check answer</summary>

Tokens are generated one at a time, so they can be sent as they appear.

</details>

## 🧩 Round 2: put in order

**Q6.** Order these: `softmax` · `embeddings` · `logits` · `tokens` · `Transformer layers`

<details><summary>👀 Check answer</summary>

tokens → embeddings → Transformer layers → logits → softmax

</details>

## 🎤 Teach it back

Explain "autoregressive".

<details><summary>👀 Did you cover these?</summary>

The model's own output becomes part of its next input.

</details>

## 📊 Score yourself

**___ / 6**

| Score | Do this |
|---|---|
| 5+ | Move to the next section |
| Below 5 | Reread the [notes](../Notes.md), retry only the ones you missed tomorrow |

---

[Next section →](5-picking-a-token.md)
