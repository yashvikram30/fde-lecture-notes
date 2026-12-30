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

### Q6. What is in an LLM API response besides the answer?

<details><summary>👀 Check answer</summary>

Metadata: response id, model, status and **token usage**. The text goes to the user; the metadata helps you track cost, speed and problems.

</details>

### Q7. Why are tokens an engineering concern and not only a billing detail?

<details><summary>👀 Check answer</summary>

Tokens drive **cost** (billed per token), **latency** (more tokens, slower), and **context size** (input plus output must fit the window). Long histories and big documents raise all three.

</details>

### Q8. Why use a library instead of calling the HTTP API yourself?

<details><summary>👀 Check answer</summary>

For a tiny app you could call HTTP directly. A library handles messages, memory, streaming, tools and several providers, and avoids being tied to one provider's format.

</details>

### Q9. Why is mixing "summarize this" and the customer's text in one message a problem?

<details><summary>👀 Check answer</summary>

Instructions and data look the same to the model, so text in the data can act like an instruction (prompt injection). Putting your rules in the system role separates them, although it is not a full security measure.

</details>

---

[📖 Back to the notes](../Notes.md)
