# 🎤 Lecture 03: interview questions

Answer out loud, then check.

### Q1. What is the difference between an LLM and ChatGPT?

<details><summary>👀 Check answer</summary>

The LLM is the model that generates text. ChatGPT is an application around it that adds memory, tools, search and safety.

</details>

### Q2. How can an LLM answer "What is the weather right now?"

<details><summary>👀 Check answer</summary>

It cannot on its own. The application calls a weather tool and gives the result to the model, which writes the answer.

</details>

### Q3. What does an LLM API request need?

<details><summary>👀 Check answer</summary>

An endpoint, an API key, a model name and the input.

</details>

### Q4. Input tokens vs output tokens? Why care?

<details><summary>👀 Check answer</summary>

Input is what the model reads, output is what it generates. They affect cost, latency and context limits.

</details>

### Q5. How do you keep an API key safe?

<details><summary>👀 Check answer</summary>

Keep it in an environment variable or secret manager, on the server only, and never commit it.

</details>

---

[📖 Back to the notes](../Notes.md)
