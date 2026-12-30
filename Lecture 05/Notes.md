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

Instead of thousands of `if` statements for every phrasing, the LLM becomes a **translation layer**: natural language in, structured intent out, then normal app logic runs.

**Why not just say "always reply in JSON"?** It usually works, but sometimes you get:

| What comes back | Problem |
|---|---|
| `Sure! Here's the JSON: {...}` | Extra text breaks the parser |
| `"operation": "multiplication"` | App expects `MULTIPLY` |

You want output that follows a **contract** (fields, types, allowed values), not output that is *approximately* JSON. It joins **non-deterministic intelligence** with **deterministic software**.

## 🧰 3. What is a tool?

A **normal function** that your app offers to the model. The model sees only three things:

1. **Name**
2. **Description** (when to use it)
3. **Parameters**

It never sees the code inside.

A tool definition works like an **API contract**: "these are the actions you can use, this is what each does, these are the parameters." The LLM acts as an intelligent client choosing which one to call.

```
Tool: multiply    Description: Multiplies two numbers    Params: a (number), b (number)

User: "What is 17 times 42?"
Model replies:  { "tool": "multiply", "arguments": { "a": 17, "b": 42 } }
```

> [!TIP]
> Because the model decides from the **name and description**, write them clearly. A vague description gets the wrong tool picked. The tool itself can be later made more complex without the model noticing.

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

1. App sends the user message **plus the list of tools**.
2. The model replies with a **tool request** instead of an answer.
3. **Your app** runs the function. The model never runs your code.
4. The result goes back to the model as a new message.
5. The model decides: answer now, or request another tool.

So one user request can mean **several model calls**. The loop back to the model is the heart of an agent: **think, act, observe, think again**.

One user request can mean several model calls. "Convert $120 to rupees and split it 6 ways" needs the currency tool, **then** the calculator.

## 🗂️ 5. Two kinds of tools

| Information tools | Action tools |
|---|---|
| **Look** at the world | **Change** the world |
| Weather, search, database lookup | Send email, refund order, write file |
| Lower risk | Higher risk |

A weather tool lets the model **observe** the world. A file-writing tool lets it **change** it.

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

The **system prompt** is the agent's job description:

> You are an expert front-end builder. For each site: create a project folder, `index.html`, `style.css`, and `script.js` if useful. Use semantic HTML, keep everything inside the workspace, **list the files and read the important ones back to fix issues**, and finish only when the site is complete.

The controller stays tiny: pass the user's prompt to the model and let the tool loop decide the rest. Ask for a coffee shop, then a space-themed robotics page: **same code, same tools, different goal**. You built a *website-building agent*, not a coffee-shop generator.

## 🔒 9. Keep it safe

> [!CAUTION]
> **Tool = capability + permission.** The LLM is never the security boundary. Your app is.

| Rule | Example |
|---|---|
| **Least capability** | Give "write file", not "run any command" |
| **Sandbox** | The agent can touch one folder only |
| **Check inputs** | Reject paths like `../../secret.txt` |
| **Human in the loop** | A person approves a ₹50,000 refund before it runs |

**Path check** (the model might ask for `../../secret.txt`):

```python
from pathlib import Path
WORKSPACE = Path("generated-sites").resolve()

def safe_path(p: str) -> Path:
    target = (WORKSPACE / p).resolve()
    if not target.is_relative_to(WORKSPACE):       # Python 3.9+
        raise ValueError("Path outside workspace is not allowed")
    return target
```

`brewlab/index.html` resolves inside the workspace. `../../secret.txt` is rejected. **The model decides what it wants; the code decides what is allowed.**

**Human in the loop:** for risky tools (money, deletion, security, anything irreversible), pause before running and ask a person.

```mermaid
flowchart LR
    R[Model requests refund of 50,000] --> P{Human approves?}
    P -- yes --> E[Execute]
    P -- no --> X[Reject]
```

The more serious the action, the stronger the control.

## 📌 Five lines to keep

1. An LLM generates text; tools let it act.
2. A tool is a function with a name, description and parameters.
3. The LLM asks for the call; the app runs it and returns the result.
4. Agent = goal + LLM + tools + a loop of decide, act, observe.
5. Give the agent the least power it needs.
