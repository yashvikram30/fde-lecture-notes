# 🏋️ Rules → Machine Learning

⏱️ About 12 min. **Answer out loud or on paper before opening anything.**

## 🔥 Warm-up: brain dump

Without looking at the notes: list every way you know to make a machine "smart".

## ⚡ Round 1: quick recall

**Q1.** What does the Turing Test check?

<details><summary>👀 Check answer</summary>

Whether a human judge can tell a machine from a human using only text.

</details>

**Q2.** Name the three parts of a rule-based system.

<details><summary>👀 Check answer</summary>

Facts, rules, inference.

</details>

**Q3.** Training vs inference, in one line each.

<details><summary>👀 Check answer</summary>

**Training** adjusts the parameters. **Inference** uses them on new input.

</details>

**Q4.** Why did ELIZA seem smart?

<details><summary>👀 Check answer</summary>

It used patterns and templates ("I am X" → "Why are you X?"). Fluent is not the same as understanding.

</details>

## 🏷️ Round 2: name the learning type

**Q5.** Predict if a customer will cancel (yes/no) from past labelled records.

<details><summary>👀 Check answer</summary>

**Supervised**, classification.

</details>

**Q6.** Predict delivery time in days from past deliveries.

<details><summary>👀 Check answer</summary>

**Supervised**, regression.

</details>

**Q7.** Group 1 million unlabelled messages by similarity.

<details><summary>👀 Check answer</summary>

**Unsupervised**, clustering.

</details>

**Q8.** A bot learns chess by playing itself and being scored on wins.

<details><summary>👀 Check answer</summary>

**Reinforcement** learning.

</details>

**Q9.** A model learns by predicting the next token in raw text.

<details><summary>👀 Check answer</summary>

**Self-supervised** learning: the labels come from the data itself.

</details>

## 🐛 Round 3: spot the mistake

**Q10.** "I gave the model our refund policy in the prompt, so now it is trained on it."

<details><summary>👀 Check answer</summary>

A prompt does not train the model. It only affects the current response.

</details>

**Q11.** "Unsupervised learning classifies messages into Refund and Cancellation."

<details><summary>👀 Check answer</summary>

It only **groups** them. A human names the groups. Classifying into your categories needs labels (supervised).

</details>

**Q12.** "ML finds the truth in the data."

<details><summary>👀 Check answer</summary>

It learns patterns. Biased, wrong or old data gives a bad model.

</details>

## 🎤 Teach it back

Explain the difference between normal programming and machine learning.

<details><summary>👀 Did you cover these?</summary>

Programming: input + rules → output. ML: input + right answers → model, then new input + model → prediction.

</details>

## 📊 Score yourself

**___ / 12**

| Score | Do this |
|---|---|
| 9+ | Move to the next section |
| Below 9 | Reread the [notes](../Notes.md), retry only the ones you missed tomorrow |

---

[Next section →](3-neural-networks.md)
