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

**Why a separate system role?** If you paste "stay professional, only answer food questions" onto every user message, **your instructions and the user's words are mixed**. The system role gives them different jobs: rules vs request.

A good system prompt defines four things:

| Part | Example |
|---|---|
| **Role** | "You are a support agent for a food-delivery app" |
| **Task** | "Help with order problems" |
| **Behaviour** | "Be polite, ask one question at a time" |
| **Constraints** | "Never invent order details. Refuse unrelated topics" |

> [!WARNING]
> A system prompt **guides**, it does not guarantee. The model is probabilistic. Real rules need **app logic, permissions, input and output validation, structured outputs, tools, guardrails and external checks**.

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

**Illusion of memory:** yesterday you said "I teach Java". Today you ask "What do I teach?" and it answers "Java". It feels like the model remembered you. Really the **app stored it, fetched it and added it to today's context**.

### Why context changes the answer

The model works out: **P(next token | everything it was sent)**. Change the context and you change the odds, so you change the answer.

| Context | "Explain Docker" gets |
|---|---|
| "The user is a complete beginner. Use an analogy." | Shipping containers, no jargon |
| "The user is a backend engineer." | Namespaces, images, isolation |

The question and the model are the same. **Only the context changed.**

> [!NOTE]
> A bigger window is not a reason to fill it. Handing someone hundreds of thousands of pages to answer "what did Rohit say about Java?" does not help. Aim for the **right** context, not the **maximum** context.

## ⚡ 6. Streaming

| Without streaming | With streaming |
|---|---|
| Wait, then see the whole answer | See tokens as they are generated |

It **feels** faster. The model does not generate any faster.

## 🌀 7. Hallucination

A hallucination is a **confident, fluent answer that is false**.

**Why:** the model predicts a *likely* next token. It does not check facts. "X beat Y in the final by Z runs" is a normal sentence pattern, so it can write one about a 2038 World Cup that has not happened.

| Fluent | Grammatical | Detailed | Confident | **True** |
|---|---|---|---|---|
| ✅ | ✅ | ✅ | ✅ | ❓ separate question |

**Why it sounds sure:** even "The answer is definitely..." is just generated text. Confident wording is not evidence of confident knowledge.

**When it happens more:**

- Missing information
- Outdated knowledge
- Misleading question (it accepts a false premise)

> [!WARNING]
> The dangerous kind is **coherent fabrication**, not nonsense. "Java was created in 1992 by James Gosling at IBM" is mostly right and has one wrong detail, so people believe it.

**A test you can run:** ask about a made-up thing as if it were real ("Explain Aditya Tandon's 2018 Law of Constant-Time Sorting"). A weak model invents a definition, history and examples. A better one says it cannot verify it. Reliability must be **engineered and evaluated**, not assumed.

**How to reduce it:** RAG, search, tools, structured outputs, validation, evaluations, guardrails. None of them make it zero.

> [!CAUTION]
> Sounding sure is not the same as being right.

## 🏗️ 8. A real app is more than user to LLM

```mermaid
flowchart LR
    U[User] --> A[App logic] --> S[System instructions] --> H[History and context management]
    H --> M[Memory, retrieval, tools] --> L[LLM] --> V[Validation] --> R[Response]
```

The LLM is **one component**. The rest is engineering.

## 📌 Five lines to keep

1. The model is stateless; the app creates the conversation.
2. System = rules, user = request, assistant = past replies.
3. History is what you store; context is what you send.
4. Putting something in a prompt does not train the model.
5. Fluent does not mean true.
