# 🏋️ Picking a token

⏱️ About 8 min. **Answer out loud or on paper before opening anything.**

## 🔥 Warm-up: brain dump

Without looking at the notes: name every way you know to choose the next token.

## ⚡ Round 1: quick recall

**Q1.** What does greedy decoding do?

<details><summary>👀 Check answer</summary>

Always picks the highest-probability token.

</details>

**Q2.** What does sampling do?

<details><summary>👀 Check answer</summary>

Picks like a weighted lottery.

</details>

**Q3.** Which part chooses the token: the model or the decoder?

<details><summary>👀 Check answer</summary>

The **decoder**. The model only gives probabilities.

</details>

## 🧮 Round 2: work it out

**Q4.** Logits are 6 and 4. What are they at T = 2? At T = 0.5?

<details><summary>👀 Check answer</summary>

T = 2 → **3 and 2** (closer together). T = 0.5 → **12 and 8** (further apart).

</details>

**Q5.** Java 40%, Python 35%. Over 100 samples, about how often is Python picked?

<details><summary>👀 Check answer</summary>

About **35** times.

</details>

## 🕵️ Round 3: which setting?

**Q6.** Extracting an invoice number from a document.

<details><summary>👀 Check answer</summary>

**Low** temperature: you want consistency.

</details>

**Q7.** Brainstorming 20 startup names.

<details><summary>👀 Check answer</summary>

**Higher** temperature: you want variety.

</details>

**Q8.** "Raising temperature makes the model know more." True?

<details><summary>👀 Check answer</summary>

**False.** It changes randomness, not knowledge.

</details>

## 🎤 Teach it back

Explain temperature without using maths.

<details><summary>👀 Did you cover these?</summary>

Low: the model sticks to its favourites. High: it gives unlikely options more of a chance, so more variety and more mistakes.

</details>

## 📊 Score yourself

**___ / 8**

| Score | Do this |
|---|---|
| 6+ | Move to the next section |
| Below 6 | Reread the [notes](../Notes.md), retry only the ones you missed tomorrow |

---

[Back to the practice menu](README.md)
