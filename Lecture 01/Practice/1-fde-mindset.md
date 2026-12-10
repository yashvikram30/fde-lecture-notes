# 🏋️ The FDE mindset

⏱️ About 8 min. **Answer out loud or on paper before opening anything.**

## 🔥 Warm-up: brain dump

Without looking at the notes: write what a Forward Deployed Engineer does, in one sentence.

## ⚡ Round 1: quick recall

**Q1.** A client says "We want an AI chatbot." Is that a request or a requirement?

<details><summary>👀 Check answer</summary>

A **request** (a proposed solution). The requirement is the problem: resolve customer issues faster without losing accuracy or trust.

</details>

**Q2.** What do **Forward** and **Deployed** mean?

<details><summary>👀 Check answer</summary>

**Forward:** close to one customer's problem. **Deployed:** placed where the problem is, and taking the solution into production.

</details>

**Q3.** Name the three attempts at the support problem, in order.

<details><summary>👀 Check answer</summary>

Rules → ML classifier → general LLM.

</details>

## 🎯 Round 2: pick one

**Q4.** The bot replies "30-day returns!" but the policy is 7 days. Why?

- A. The LLM was not given the company policy
- B. The temperature was too low
- C. The user typed in Hinglish

<details><summary>👀 Check answer</summary>

**A.** A general LLM does not know your company unless you provide the information.

</details>

**Q5.** The bot says "Your order is cancelled." What has definitely happened?

- A. The order is cancelled
- B. Text was generated
- C. The database was updated

<details><summary>👀 Check answer</summary>

**B.** Saying is not doing.

</details>

## 🧩 Round 3: put in order

**Q6.** Order these: `API call` · `app validates` · `confirmed reply` · `LLM picks action` · `DB update` · `request`

<details><summary>👀 Check answer</summary>

request → LLM picks action → app validates → API call → DB update → confirmed reply

</details>

## 🕵️ Round 4: real scenario

**Q7.** A hospital asks for "an AI that answers patient calls". Write three questions you would ask before building anything.

<details><summary>👀 Check answer</summary>

Examples: What problem hurts most today? How are calls handled now? What data and systems exist? What must never go wrong? When must a human take over? How will we measure success?

</details>

**Q8.** You are about to let a bot issue refunds. Name three safety checks.

<details><summary>👀 Check answer</summary>

Is the user allowed? Is the order eligible and the ID correct? What if the API fails? Do large refunds need human approval? Is everything logged?

</details>

## 🎤 Teach it back

Explain to a friend why an LLM alone is not a product.

<details><summary>👀 Did you cover these?</summary>

It does not know company data, can be confidently wrong, and cannot act. It needs knowledge, APIs, validation, security and human oversight around it.

</details>

## 📊 Score yourself

**___ / 8**

| Score | Do this |
|---|---|
| 6+ | Move to the next section |
| Below 6 | Reread the [notes](../Notes.md), retry only the ones you missed tomorrow |

---

[Next section →](2-rules-to-ml.md)
