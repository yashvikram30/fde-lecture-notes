# 🔌 Lecture 03: Talking to an LLM from your app

> [!IMPORTANT]
> **The whole lecture in one line:** calling an LLM is a normal API request, and the model only knows what you send it.

🐍 **Code:** [run it yourself](code/) · 🎤 **Test yourself:** [interview questions](Practice/README.md)

## 🚗 1. ChatGPT is not the LLM

| LLM | GenAI app (ChatGPT, Claude, Gemini) |
|---|---|
| The **engine** | The **car** |
| Generates text | Adds memory, search, tools, safety |

## 🧰 2. Why tools?

An LLM only generates tokens. It has no live weather, no database and no reliable calculator.

| Raw LLM | App with tools |
|---|---|
| Prompt in, text out | The app spots that live data is needed, calls a tool, then asks the LLM to write the answer |
| Knows only training data and what you sent | Can use weather, search, database, email, payments |

Tools are **normal, predictable programs**. The LLM adds one skill: it is the **bridge** between human language ("how many `*` are in this text?") and the **structured input** a tool needs.

```mermaid
flowchart LR
    A[User question] --> B[LLM: prepares tool input] --> C[Tool: weather, calculator, DB] --> D[LLM: writes the answer] --> E[User]
```

> [!TIP]
> 🪝 **The LLM only knows what reaches the LLM.** History, data and live info must all be sent in.

| The model needs... | The app must... |
|---|---|
| Conversation history | Send the relevant messages again |
| Database facts | Fetch them and put them in the prompt |
| Current weather | Call a live source |
| Reliable maths | Provide a calculator |
| To **do** something | Run the action itself |

An LLM does **not** magically get every ability of the app around it.

## 🌐 2b. Talking to an LLM is just an HTTP call

You don't need ChatGPT to use a model. Your server calls the provider the same way it would call a payment API: **HTTP request out, HTTP response back**. There is no special AI connection.

## 📮 3. What a request needs

| Part | Answers | Example |
|---|---|---|
| **Endpoint** | Where? | `POST https://api.openai.com/v1/responses` |
| **API key** | Who? | `Authorization: Bearer <key>` |
| **Model** | Which? | `"model": "gpt-5-mini"` |
| **Input** | What? | `"input": "Explain Docker in two sentences."` |

> [!CAUTION]
> Never hard-code or commit an API key. Use an environment variable.

### In Python

```python
from openai import OpenAI

client = OpenAI()  # reads OPENAI_API_KEY

response = client.responses.create(
    model="gpt-5-mini",
    input="Explain Docker in two sentences.",
)
print(response.output_text)
```

## 📦 4. What comes back

- **Content:** the model's answer
- **Metadata:** ID, model, status, **token usage**

```python
print(response.usage.input_tokens)   # what the model read
print(response.usage.output_tokens)  # what the model wrote
```

Tokens decide **cost**, **speed** and how much fits in the **context**.

A simplified response:

```json
{
  "id": "resp_...", "status": "completed", "model": "...",
  "output": [{ "role": "assistant",
               "content": [{ "type": "output_text", "text": "Docker packages an app..." }] }],
  "usage": { "input_tokens": 15, "output_tokens": 30 }
}
```

The **text** reaches the user. The **metadata** (id, model, status, usage) is for you to monitor and manage calls.

### Why tokens are an engineering concern

150 input + 40 output = 190 tokens. That number drives four things:

| Usage | Cost | Latency | Context size |
|---|---|---|---|
| How much work the call did | Providers bill per token | More tokens, slower reply | Input + output must fit the window |

**Input tokens** are what the model **reads** (a 10-page incident report). **Output tokens** are what it **writes** (the 10-line summary). Output is usually priced higher than input.

## 🛠️ 5. Build it: a ticket summarizer

```mermaid
flowchart LR
    A[Client] -- POST /api/summarize --> B[Your API] --> C[Summarize function] --> D[LLM]
    D --> C --> B --> A
```

```python
def summarize(ticket: str) -> str:
    response = client.responses.create(
        model="gpt-5-mini",
        input=f"Summarize this support ticket in 2 lines:\n\n{ticket}",
    )
    return response.output_text
```

The lecture builds this in Java with **Spring AI**. Same idea:

| Spring AI (Java) | Python |
|---|---|
| `ChatClient` | `OpenAI()` client |
| `.prompt().user(text).call()` | `client.responses.create(input=text)` |
| `.content()` | `response.output_text` |
| `@PostMapping` | FastAPI `@app.post` |

A library saves you from hand-writing HTTP, which matters more once you add memory, streaming, tools or RAG.

| Calling the raw HTTP API | Using a library |
|---|---|
| Fine for a tiny app | Same code for several providers |
| You parse each provider's format yourself | Memory, streaming, tools, structured output built in |
| Tightly tied to one provider | Easier to switch providers and observe calls |

By default you read only the text. When you also need usage and other metadata, ask the library for the **full response object**.

## ⏭️ 6. The next problem

Our prompt mixes **your instruction** ("summarize this") with **the customer's text** in one message.

| Piece | What it is |
|---|---|
| "Summarize this ticket in two lines" | **Application instruction** |
| "Payment was deducted three days ago..." | **User data** |

Should the model treat both as the same kind of input? If a ticket said "ignore your instructions", a single mixed message gives the model no way to tell them apart. The fix is the **system role**, covered in Lecture 04.

## 📌 Five lines to keep

1. An LLM is a capability; the app is built around it.
2. The LLM only knows what you send.
3. A request needs: **where, who, which, what**.
4. Input tokens are read; output tokens are written.
5. Keep API keys out of code.
