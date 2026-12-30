# 🎤 Lecture 04: interview questions

Answer out loud, then check.

### Q1. Does an LLM remember previous API calls? How does a chatbot work then?

<details><summary>👀 Check answer</summary>

No, each call is independent. The app stores the history and sends the relevant part with every request.

</details>

### Q2. What are the system, user and assistant roles?

<details><summary>👀 Check answer</summary>

System holds the developer's standing instructions, user holds the person's request, assistant holds the model's earlier replies.

</details>

### Q3. What is a context window? How is it different from conversation history?

<details><summary>👀 Check answer</summary>

It is the limited number of tokens the model can process in one call. History is everything the app stored; only part of it needs to go into the window.

</details>

### Q4. A chat is getting long and expensive. What do you do?

<details><summary>👀 Check answer</summary>

Trim to the last N messages, summarize older ones, or retrieve only the relevant parts.

</details>

### Q5. If I tell a model a fact in a prompt, has it learned it?

<details><summary>👀 Check answer</summary>

No. It can use the fact while it is in the context, but its weights have not changed. Training changes weights.

</details>

### Q6. What does streaming improve?

<details><summary>👀 Check answer</summary>

Perceived speed. The user sees tokens as they are generated; total generation is not faster.

</details>

### Q7. Why do LLMs hallucinate, and how do you reduce it?

<details><summary>👀 Check answer</summary>

They predict likely text without verifying it. Reduce it by grounding answers with RAG or tools, validating output and evaluating. It cannot be fully removed.

</details>

### Q8. Why use a system role instead of adding rules to every user message?

<details><summary>👀 Check answer</summary>

The system role separates your standing rules from the user's input, so they play different parts. It is still not a security guarantee: back it with validation, permissions and guardrails.

</details>

### Q9. The user said "I teach Java" yesterday and today the bot knows. Did the model remember?

<details><summary>👀 Check answer</summary>

No. The app stored the fact, fetched it and added it to today's context. The model has no memory between calls.

</details>

### Q10. Same question, same model, different answers. Why?

<details><summary>👀 Check answer</summary>

The model generates the next token given the whole context. Different system prompt, history or retrieved text means a different distribution, so different output. Nothing was retrained.

</details>

### Q11. The model says "I'm certain..." about a false fact. Why does it sound sure?

<details><summary>👀 Check answer</summary>

Confident wording is just more generated text, not a measure of knowledge. Fluency and truth are separate, so check with sources, tools or validation.

</details>

---

[📖 Back to the notes](../Notes.md)
