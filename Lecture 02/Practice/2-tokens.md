# 🏋️ Text → numbers

⏱️ About 9 min. **Answer out loud or on paper before opening anything.**

## 🔥 Warm-up: brain dump

Without looking at the notes: write the steps from a sentence to numbers the model can use.

## ⚡ Round 1: quick recall

**Q1.** Is one token always one word?

<details><summary>👀 Check answer</summary>

No. It can be part of a word, punctuation or a symbol.

</details>

**Q2.** Why not one token per word?

<details><summary>👀 Check answer</summary>

The vocabulary gets huge and new words keep appearing.

</details>

**Q3.** Why not one token per character?

<details><summary>👀 Check answer</summary>

Sequences get very long.

</details>

## 🧮 Round 2: work it out

**Q4.** Using "1 token ≈ 4 characters", about how many tokens is 2,000 characters of English?

<details><summary>👀 Check answer</summary>

About **500**. It is only a rough estimate.

</details>

**Q5.** Split `unbelievable` the way a tokenizer might.

<details><summary>👀 Check answer</summary>

`un + believ + able` (the real split depends on the tokenizer).

</details>

## 🐛 Round 3: spot the mistake

**Q6.** "cat = 1 and car = 4, so car is bigger than cat."

<details><summary>👀 Check answer</summary>

IDs are only labels, like roll numbers.

</details>

**Q7.** "The token ID holds the meaning."

<details><summary>👀 Check answer</summary>

The **embedding** is the learned representation. The ID just says which token.

</details>

**Q8.** "Dog bites man and man bites dog look the same to the model."

<details><summary>👀 Check answer</summary>

No. Position information tells them apart.

</details>

## 🎤 Teach it back

Explain an embedding to someone who has never coded.

<details><summary>👀 Did you cover these?</summary>

A list of numbers for each token, learned in training, so that related things get related numbers.

</details>

## 📊 Score yourself

**___ / 8**

| Score | Do this |
|---|---|
| 6+ | Move to the next section |
| Below 6 | Reread the [notes](../Notes.md), retry only the ones you missed tomorrow |

---

[Next section →](3-attention.md)
