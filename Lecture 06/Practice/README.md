# 🎤 Lecture 06: interview questions

Answer out loud, then check.

### Q1. How does an LLM generate text, and why does that make streaming possible?

<details><summary>👀 Check answer</summary>

It predicts one next token, appends it, and predicts again (autoregressive). The pieces already exist one at a time, so the server can forward them as they appear instead of waiting for the end.

</details>

### Q2. Does streaming make the model faster?

<details><summary>👀 Check answer</summary>

No. Total generation time stays about the same. Streaming lowers **time to first token**, so the app feels faster.

</details>

### Q3. What is time to first token? What affects it?

<details><summary>👀 Check answer</summary>

The time from sending until the first text shows. The model must read the whole input (system prompt, history, new message) first, so a longer prompt or history raises it, and so do queueing and network.

</details>

### Q4. Is a token the same as a streamed chunk?

<details><summary>👀 Check answer</summary>

No. Tokens are the model's units, provider chunks are how the API groups them, and network chunks depend on buffering. Code must not depend on chunk boundaries: just append whatever arrives.

</details>

### Q5. SSE or WebSockets for streaming a chat answer?

<details><summary>👀 Check answer</summary>

SSE (or plain streamed text). The data flows one way, server to client, over normal HTTP. WebSockets add two-way messaging you do not need here. Streaming itself does not require SSE.

</details>

### Q6. A user says "it works locally but the answer appears all at once in production." Where do you look?

<details><summary>👀 Check answer</summary>

Anything that buffers the response between server and browser: a reverse proxy, CDN, or host setting. Also check the backend is not collecting chunks, and the frontend is not using `response.text()`.

</details>

### Q7. Why does `await response.text()` break streaming?

<details><summary>👀 Check answer</summary>

`fetch` resolves when the headers arrive, but `text()` waits for the **entire** body. Use `response.body.getReader()` and read pieces in a loop.

</details>

### Q8. Why do you need `TextDecoder` with `{ stream: true }`?

<details><summary>👀 Check answer</summary>

The network carries bytes. A multi-byte character (for example in Hindi or an emoji) can be split across two chunks. `stream: true` keeps the incomplete bytes until the rest arrives, so you do not get broken characters.

</details>

### Q9. How do you store a streamed answer in conversation history?

<details><summary>👀 Check answer</summary>

For each chunk, send it to the user **and** append it to a buffer. When the stream finishes, save the buffer as **one** assistant message. Saving each chunk separately would corrupt the next prompt.

</details>

### Q10. What if the stream fails halfway? What do you do with history?

<details><summary>👀 Check answer</summary>

Decide on purpose. Common choices: drop the partial answer and show an error with a retry, or keep it marked as incomplete. Never leave history with a user message that has no matching reply without handling it. On the UI, remove the half-built bubble or label it.

</details>

### Q11. What changes in the UI code compared to non-streaming?

<details><summary>👀 Check answer</summary>

Create the assistant bubble once on the first chunk, append every chunk to it, hide the typing indicator at the first chunk, keep scrolled to the bottom, and clean up on error.

</details>

### Q12. Why is the class demo's history not production-ready?

<details><summary>👀 Check answer</summary>

It is one shared in-memory list, so users would see each other's context and concurrent requests race. Production needs history per conversation or user, stored safely, and trimmed to fit the context window.

</details>

### Q13. Name the stream type in Java, JavaScript and Python.

<details><summary>👀 Check answer</summary>

Java (Reactor): `Flux<String>`. JavaScript: `ReadableStream`. Python: an `AsyncIterator` or `async` generator. Same idea: values that arrive over time.

</details>

## 🧩 Scenario

Your support chatbot shows a spinner for 6 seconds, then the whole answer. Leadership asks you to "make it faster" without changing the model.

<details><summary>👀 Check answer</summary>

Add streaming end to end: provider stream, backend generator, streamed HTTP response, `ReadableStream` reader in the browser, one growing bubble. Total time stays the same but the first words show in about a second. Also measure TTFT, check proxy buffering, and keep one assistant message in history.

</details>
