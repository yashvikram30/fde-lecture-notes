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

```mermaid
flowchart LR
    A[User question] --> B[LLM: prepares tool input] --> C[Tool: weather, calculator, DB] --> D[LLM: writes the answer] --> E[User]
```

> [!TIP]
> 🪝 **The LLM only knows what reaches the LLM.** History, data and live info must all be sent in.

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

## ⏭️ 6. The next problem

Our prompt mixes **your instruction** ("summarize this") with **the customer's text** in one message. Should they be treated the same? That is the next topic.

## 📌 Five lines to keep

1. An LLM is a capability; the app is built around it.
2. The LLM only knows what you send.
3. A request needs: **where, who, which, what**.
4. Input tokens are read; output tokens are written.
5. Keep API keys out of code.
