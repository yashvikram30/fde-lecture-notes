# 🤖 Lecture 05: Tools and AI agents

> [!IMPORTANT]
> **The whole lecture in one line:** an LLM can only produce text; give it tools and a loop, and it can act.

🎤 **Test yourself:** [interview questions](Practice/README.md)

## 🧠 1. Writing an action is not doing it

Ask an LLM to create a folder and it writes `mkdir portfolio`. No folder appears.

| LLM = 🧠 Brain | Tools = ✋ Hands |
|---|---|
| Understands and decides | Calculator, database, weather, files, email |

## 🔄 2. The LLM as a translator

People say the same thing many ways. Code needs one fixed shape.

| The user says | The LLM turns it into |
|---|---|
| "My burger never arrived, I want my money back" | intent: refund, reason: not delivered, item: burger |
| "Where is my pizza?" | intent: order status |

Asking nicely for JSON is not reliable enough. Software needs a **defined contract** (structured output).

## 🧰 3. What is a tool?

A **normal function** that your app offers to the model. The model sees only three things:

1. **Name**
2. **Description** (when to use it)
3. **Parameters**

It never sees the code inside.

## 🔁 4. How a tool call works

```mermaid
sequenceDiagram
    participant U as User
    participant A as Your app
    participant L as LLM
    participant T as Tool
    U->>A: What is 53 × 29?
    A->>L: Question + list of tools
    L->>A: Please run multiply(53, 29)
    A->>T: Run it
    T->>A: 1537
    A->>L: Here is the result
    L->>A: 53 × 29 is 1,537
    A->>U: Answer
```

> [!TIP]
> 🪝 **The LLM asks. Your app executes.**

One user request can mean several model calls. "Convert $120 to rupees and split it 6 ways" needs the currency tool, **then** the calculator.

## 🗂️ 5. Two kinds of tools

| Information tools | Action tools |
|---|---|
| **Look** at the world | **Change** the world |
| Weather, search, database lookup | Send email, refund order, write file |
| Lower risk | Higher risk |

## 🪜 6. From LLM to agent

| Level | What it can do |
|---|---|
| 1. Raw LLM | Answer with text |
| 2. LLM + one tool | Delegate one task |
| 3. LLM + many tools | Choose the right one |
| 4. Many steps toward a goal | 👈 This is an **agent** |

An agent has six parts: **goal, decision maker (LLM), actions (tools), environment, observations, loop**.

```mermaid
flowchart LR
    G[Goal] --> D[Decide] --> A[Act] --> O[Observe] --> Q{Done?}
    Q -- No --> D
    Q -- Yes --> F[Final answer]
```

## 🆚 7. Workflow vs agent

| Workflow | Agent |
|---|---|
| You define **what** and **how** | You define **what** |
| Fixed steps | The LLM picks the steps |
| Predictable | Flexible |

Real systems often mix both.

## 🌐 8. Example: a website builder agent

Four tools are enough: **create folder, write file, read file, list files**.

You say "build a landing page for a coffee shop". It creates the files, reads them back, fixes problems and stops when done. A different request needs no new code.

## 🔒 9. Keep it safe

> [!CAUTION]
> **Tool = capability + permission.** The LLM is never the security boundary. Your app is.

| Rule | Example |
|---|---|
| **Least capability** | Give "write file", not "run any command" |
| **Sandbox** | The agent can touch one folder only |
| **Check inputs** | Reject paths like `../../secret.txt` |
| **Human in the loop** | A person approves a ₹50,000 refund before it runs |

## 📌 Five lines to keep

1. An LLM generates text; tools let it act.
2. A tool is a function with a name, description and parameters.
3. The LLM asks for the call; the app runs it and returns the result.
4. Agent = goal + LLM + tools + a loop of decide, act, observe.
5. Give the agent the least power it needs.
