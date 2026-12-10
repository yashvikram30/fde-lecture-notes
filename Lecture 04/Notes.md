# 💬 Lecture 04: Building a chatbot

> [!IMPORTANT]
> **The whole lecture in one line:** the model remembers nothing, so your app decides what it sees on every call.

🎤 **Test yourself:** [interview questions](Practice/README.md)

## 🧠 1. The model has no memory

Each API call is independent.

| What you send | What the model can do |
|---|---|
| Only "Yes." | Nothing useful. Yes to *what*? |
| The earlier messages + "Yes." | Understands and continues |

So the **app saves the conversation** and sends the relevant part again each time.

## 🎭 2. The three roles

| Role | Who's talking | Example |
|---|---|---|
| **System** | The developer: standing rules | "You are a support agent. Do not invent order details." |
| **User** | The person asking | "My food hasn't arrived." |
| **Assistant** | The model's earlier replies | "Sorry! Wait, or get a refund?" |

A good system prompt defines four things: **role, task, behaviour, constraints**.

> [!WARNING]
> A system prompt **guides**, it does not guarantee. Real rules need app logic, permissions, validation and guardrails.

## 📄 3. Context window

The **context window** is the limited number of tokens the model can work with in one call. Think of it as one sheet of paper.

```mermaid
flowchart LR
    A[System rules] --> F[Context window]
    B[Past messages] --> F
    C[New question] --> F
    D[Retrieved docs and tool results] --> F
    F --> G[LLM] --> H[Answer]
```

Input **and** output share this space.

### History is not the context window

| Conversation history | Context window |
|---|---|
| Everything the app **stored** | What is **sent** to the model now |
| Can be 1000 messages | Maybe the last 20 + system rules + question |

## 📈 4. Long chats cost more

System prompt 100 tokens, each turn 200, new question 50:

| Past turns sent | Input tokens |
|---|---|
| 1 | **350** |
| 20 | **4,150** |

The question is still 50 tokens. The history is what grew.

**Ways to manage it:**

1. Keep only the last N messages
2. Keep the first few + the recent ones
3. Summarize old messages, keep recent ones
4. Pick only the relevant information

> [!TIP]
> 🪝 **Right context beats more context.** A bigger window is not a reason to send everything.

## 🎓 5. Prompting is not training

| Prompting | Training |
|---|---|
| Adds information to the context | Changes the model's **weights** |
| Lasts while it is in the context | Lasts in the model |
| What you do on every call | Predict → measure error → adjust → repeat |

"Memory" in an app works like this:

```mermaid
flowchart LR
    A[Database] --> B[Fetch facts about the user] --> C[Add to context] --> D[LLM]
```

The app remembered. The model did not.

Same question, different context, different answer: "Explain Docker" gets an analogy for a beginner and namespaces for a backend engineer.

## ⚡ 6. Streaming

| Without streaming | With streaming |
|---|---|
| Wait, then see the whole answer | See tokens as they are generated |

It **feels** faster. The model does not generate any faster.

## 🌀 7. Hallucination

A hallucination is a **confident, fluent answer that is false**.

**Why:** the model predicts a *likely* next token. It does not check facts.

**When it happens more:**

- Missing information
- Outdated knowledge
- Misleading question (it accepts a false premise)

**How to reduce it:** RAG, search, tools, validation, evaluations, guardrails. None of them make it zero.

> [!CAUTION]
> Sounding sure is not the same as being right.

## 📌 Five lines to keep

1. The model is stateless; the app creates the conversation.
2. System = rules, user = request, assistant = past replies.
3. History is what you store; context is what you send.
4. Putting something in a prompt does not train the model.
5. Fluent does not mean true.
