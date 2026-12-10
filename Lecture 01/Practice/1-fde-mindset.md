# 🎤 The FDE mindset

Answer out loud as if in an interview, then check.

### Q1. What does a Forward Deployed Engineer do?

<details><summary>👀 Check answer</summary>

Works closely with a customer, finds the real problem, builds a solution around their existing systems and takes it to production.

</details>

### Q2. A client says "We want an AI chatbot." What do you do first?

<details><summary>👀 Check answer</summary>

Find the problem behind the request: what is slow or broken, how it works today, the constraints and how success is measured. The chatbot is only one possible solution.

</details>

### Q3. Why is an LLM alone not enough for customer support?

<details><summary>👀 Check answer</summary>

It does not know company data, can be confidently wrong and cannot perform actions. It needs company knowledge, APIs, validation, security and human oversight.

</details>

### Q4. How would you let an LLM cancel orders safely?

<details><summary>👀 Check answer</summary>

The LLM only picks the action. The app checks permission and eligibility, calls the API, confirms the database update and then replies. Risky cases go to a human.

</details>

---

[Next section →](2-rules-to-ml.md)
