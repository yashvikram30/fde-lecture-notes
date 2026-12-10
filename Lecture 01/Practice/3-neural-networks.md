# 🏋️ Neural networks

⏱️ About 6 min. **Answer out loud or on paper before opening anything.**

## 🔥 Warm-up: brain dump

Without looking at the notes: draw one neuron with its inputs.

## ⚡ Round 1: quick recall

**Q1.** What is feature engineering?

<details><summary>👀 Check answer</summary>

Humans manually deciding which characteristics the model should look at.

</details>

**Q2.** What does a weight tell you?

<details><summary>👀 Check answer</summary>

How much an input matters.

</details>

**Q3.** What is representation learning?

<details><summary>👀 Check answer</summary>

The network learns useful features itself from data.

</details>

## 🧮 Round 2: work it out

**Q4.** A ticket is urgent if `z ≥ 5`. Weights: says "urgent" = 1, payment failed = 3, locked out = 4. A customer is locked out and their payment failed, but never says "urgent". Urgent?

<details><summary>👀 Check answer</summary>

z = 0·1 + 1·3 + 1·4 = **7**, so yes.

</details>

**Q5.** Same weights. A customer only writes "urgent!!!". Urgent?

<details><summary>👀 Check answer</summary>

z = **1**, so no. The word alone has a low weight.

</details>

## 🔗 Round 3: match

**Q6.** Match **CNN** and **RNN/LSTM** to: images, text sequences.

<details><summary>👀 Check answer</summary>

CNN → images. RNN/LSTM → text sequences.

</details>

## 🎤 Teach it back

Explain why neural networks beat hand-picked features.

<details><summary>👀 Did you cover these?</summary>

Hand-picking is slow, misses patterns and does not transfer. Networks learn the features by adjusting weights.

</details>

## 📊 Score yourself

**___ / 6**

| Score | Do this |
|---|---|
| 5+ | Move to the next section |
| Below 5 | Reread the [notes](../Notes.md), retry only the ones you missed tomorrow |

---

[Next section →](4-language-to-gpt.md)
