# 🌊 Lecture 06: AI streaming

> [!IMPORTANT]
> **The whole lecture in one line:** streaming does not make the model faster. It shows the answer while it is still being written, and it only works if every layer between the model and the screen passes pieces along instead of waiting.

🎤 **Test yourself:** [interview questions](Practice/README.md)  
💻 **Run it:** [Python demo](code/README.md)

## 🧠 1. How an LLM writes: one token at a time

An LLM never produces a whole answer in one step. It predicts **one next token**, adds it to the text, and predicts again.

```mermaid
flowchart LR
    P["The capital of India is"] --> N1[predict] --> T1["New"]
    T1 --> N2[predict] --> T2["Delhi"]
    T2 --> N3[predict] --> T3["."]
```

Generation is **sequential** by nature (autoregressive). That is why streaming is possible at all: the pieces already exist one by one.

## 🔀 2. Generation and delivery are two different things

| Generation | Delivery |
|---|---|
| What the model does | How the text travels to the user |
| Token by token, always | Either all at once, or piece by piece |
| Streaming does **not** change it | Streaming changes **this** |

```mermaid
flowchart LR
    M[LLM] --> Pr[AI provider] --> B[Your backend] --> Br[Browser] --> U[User]
```

## ⏳ 3. Non-streaming vs streaming

| | Non-streaming | Streaming |
|---|---|---|
| Backend | Waits for the full answer | Forwards each piece as it arrives |
| User sees | Blank screen, then everything | Words appearing early |
| 8-second answer | Nothing for 8 s | First words after about 1 s |
| Total time | 8 s | Still about 8 s |

> [!TIP]
> Streaming makes the app **feel** faster, not **be** faster. It lowers *perceived* latency.

## ⏱️ 4. Two latency numbers

| Metric | Meaning | Streaming helps? |
|---|---|---|
| **Time to first token (TTFT)** | Click Send until the first text appears | ✅ A lot |
| **Total generation time** | Click Send until the answer is finished | ❌ About the same |

The model must first **read the whole input** (system prompt, history, new message) before it can write the first token. That reading time is why TTFT is never zero, and why a long history makes the first word slower.

## 🧩 5. Token, chunk, network packet: three different things

> [!WARNING]
> **LLM token ≠ provider chunk ≠ network chunk.** Do not write code that depends on where a chunk ends.

| Layer | What it is | Example |
|---|---|---|
| Model | Tokens | `Spring` `·Boot` `·is` `·great` |
| Provider | Chunks or **deltas** | `Spring` / `·Boot` / `·is great` |
| Network | Whatever the buffers produce | `Spring Boot` / `·is great` |

Your UI has one job: **whenever more text arrives, append it to the current message.**

## 🌐 6. Streaming is still plain HTTP

A normal API call is request, wait, one complete response. Streaming keeps the same HTTP response open and writes the body in parts:

```
HTTP/1.1 200 OK
Content-Type: text/plain

Spring        ← chunk
 Boot         ← chunk
 is great     ← chunk
(connection closes)
```

The status code and headers come **first**. The body keeps arriving afterwards.

## 📡 7. SSE vs WebSockets

| | SSE (Server-Sent Events) | WebSocket |
|---|---|---|
| Direction | Server → client only | Both ways |
| Built on | Normal HTTP | Its own protocol after an upgrade |
| Format | `data: ...` lines, `text/event-stream` | Any messages |
| Fits | Streaming an AI answer | Games, collaborative editing, live chat between people |

For one question and a long answer, data flows one way, so **SSE or plain streamed text is enough**. Streaming itself does **not** require SSE: SSE is just one format for it.

## 🔗 8. It must survive the whole pipeline

```mermaid
flowchart LR
    LLM --> Provider --> Backend --> HTTP --> JS[JavaScript] --> DOM[Screen]
```

One layer that **collects everything first** and the user sees no streaming. Streaming is an **end-to-end property**, not an LLM feature.

| Broken at | Typical cause |
|---|---|
| Backend | Collects chunks into one string, then returns it |
| Browser | `await response.text()` |
| In between | A proxy or CDN buffering the response |

## 🔁 9. The backend: stream one thing, remember another

The code from class (Spring AI) changes in one place:

| | Call | Returns |
|---|---|---|
| Normal | `.call().content()` | `String`, one value |
| Streaming | `.stream().content()` | `Flux<String>`, many values over time |

A `String` is a **box**. A `Flux<String>` is a **conveyor belt**. Every language has its own name for the belt:

| Language | Type |
|---|---|
| Java (Reactor) | `Flux<String>` |
| JavaScript | `ReadableStream` |
| Python | `AsyncIterator` (an `async` generator) |

## 🧾 10. Conversation history: save ONE message, not every chunk

History must hold the answer as **one assistant message**, or the next prompt would send the model a pile of fragments.

```mermaid
flowchart TD
    C[each chunk] --> B[send to browser]
    C --> F[append to buffer]
    F --> D{stream done?}
    D -- yes --> S[save the buffer as ONE assistant message]
```

| Wrong | Right |
|---|---|
| `assistant: "My"`, `assistant: " name"`, ... | `assistant: "My name is ChatGPT"` |

In Spring this is `doOnNext` (append to buffer) and `doOnComplete` (save). In Python it is the same shape:

```python
async for event in response:
    full += event.delta        # remember
    yield event.delta          # send on
history.append({"role": "assistant", "content": full})   # after the loop
```

> [!CAUTION]
> The class demo uses **one shared list** for all users. Fine to learn, wrong for production: you need history per conversation and safe for concurrent requests.

## 🖥️ 11. The frontend mistake that kills streaming

```js
const response = await fetch(url, { method: "POST", body: message });
const reply = await response.text();   // ❌ waits for the entire body
```

`await fetch()` resolves when the **headers** arrive, not when the body is done. `response.text()` then says "give me everything once it has finished". One line removes the whole effect.

## 📖 12. Reading the stream properly

```js
const reader  = response.body.getReader();   // body is a ReadableStream
const decoder = new TextDecoder();

while (true) {
  const { value, done } = await reader.read();   // value = bytes (Uint8Array)
  if (done) break;
  bubble.textContent += decoder.decode(value, { stream: true });
}
bubble.textContent += decoder.decode();          // flush leftovers
```

| Piece | Why |
|---|---|
| `response.body` | The live stream, usable before it ends |
| `getReader()` / `read()` | Pull the next piece; `done` is true at the end |
| `Uint8Array` | The network carries **bytes**, not text |
| `TextDecoder` | Turns bytes into text |
| `{ stream: true }` | A character can be split between two chunks; keep the half until the rest arrives |
| `decoder.decode()` at the end | Flush anything still held back |

## 💬 13. One bubble, many appends

> [!NOTE]
> Create the assistant bubble **once**, when the **first** chunk arrives. Then keep appending to it.

1. User sends. Show the typing indicator.
2. Request goes out. Headers arrive.
3. Wait for the **first chunk**. Hide the typing indicator. Create one empty assistant bubble.
4. Append each chunk. Scroll to the bottom.
5. On error: remove the half-built bubble and show an error message.

Scrolling after every chunk keeps the newest text visible. Production apps should stop auto-scrolling once the user scrolls up.

## 🛠️ 14. Bugs and traps to recognise

| Symptom | Likely cause |
|---|---|
| Whole answer appears at once | `response.text()`, or a backend that collects |
| Works locally, not when deployed | A proxy or host buffers the response |
| Garbled characters (`�`) | Decoded each chunk without `{ stream: true }` |
| One bubble per word | Created a bubble inside the loop |
| Model forgets its last answer | Never saved the buffer to history |
| Model sees odd fragments | Saved every chunk as its own message |
| Answer lost after an error | Saved history only on success, with no plan for partial text |

## 🗺️ 15. The full path

```mermaid
flowchart TD
    U[User] --> BR[Browser fetch]
    BR --> BE[Backend]
    BE --> AP[AI provider]
    AP --> M[LLM generates tokens]
    M --> AP2[Provider streams deltas]
    AP2 --> BE2["Backend: yield each delta + buffer it"]
    BE2 --> HT[Streamed HTTP body]
    HT --> RS[ReadableStream]
    RS --> TD[TextDecoder]
    TD --> BU[One assistant bubble grows]
    BE2 -. when done .-> HI[Save one assistant message]
```

## 📌 Seven lines to keep

1. An LLM writes one token at a time; streaming shows them as they come.
2. Streaming changes delivery, not generation, and does not shorten total time.
3. It improves time to first token, the thing users feel.
4. Tokens, provider chunks and network chunks are different; never rely on boundaries.
5. Every layer must pass pieces on; one `collect` or `response.text()` breaks it.
6. Send each chunk to the user **and** buffer it; save one message when done.
7. One bubble, many appends. Decode bytes with `TextDecoder` and `stream: true`.
