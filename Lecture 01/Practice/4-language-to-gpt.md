# 🏋️ Language models → GPT

⏱️ About 12 min. **Answer out loud or on paper before opening anything.**

## 🔥 Warm-up: brain dump

Without looking at the notes: write the path from counting words to GPT.

## ⚡ Round 1: quick recall

**Q1.** Give one example of the same word with two meanings.

<details><summary>👀 Check answer</summary>

River **bank** / money **bank**.

</details>

**Q2.** What does GPT stand for?

<details><summary>👀 Check answer</summary>

Generative Pre-trained Transformer.

</details>

**Q3.** What question does attention ask?

<details><summary>👀 Check answer</summary>

Which other words help me understand this one right now?

</details>

## 🧮 Round 2: work it out

**Q4.** Text: "I like tea. I like tea. I like coffee." What is `P(tea | like)`?

<details><summary>👀 Check answer</summary>

**2/3**.

</details>

**Q5.** How many previous words does a trigram model use?

<details><summary>👀 Check answer</summary>

**Two**.

</details>

## 🔧 Round 3: what fixed what?

**Q6.** What problem of **n-grams** did neural language models address?

<details><summary>👀 Check answer</summary>

Sparsity and not seeing that similar words (buyer, customer) are related.

</details>

**Q7.** What problem of **RNNs** did attention address?

<details><summary>👀 Check answer</summary>

Everything was squeezed into one memory, so distant words got lost.

</details>

## 🐛 Round 4: true or false?

**Q8.** "A Transformer has attention, so it knows what is true."

<details><summary>👀 Check answer</summary>

**False.** Attention gives no guarantee of truth, fresh data, private data or the ability to act.

</details>

**Q9.** "A pre-trained model learns language from scratch for each app."

<details><summary>👀 Check answer</summary>

**False.** It is trained once on huge data and reused.

</details>

## 🎤 Teach it back

Explain attention using the sentence "The animal did not cross the street because it was tired."

<details><summary>👀 Did you cover these?</summary>

"it" needs context. It gives more weight to "animal" than "street". These weights are learned, not hand-written.

</details>

## 📊 Score yourself

**___ / 9**

| Score | Do this |
|---|---|
| 7+ | Move to the next section |
| Below 7 | Reread the [notes](../Notes.md), retry only the ones you missed tomorrow |

---

[Back to the practice menu](README.md)
