# 🎤 Lecture 05: interview questions

Answer out loud, then check.

### Q1. What is tool calling?

<details><summary>👀 Check answer</summary>

The app describes functions to the model. The model replies with which function to run and with what arguments. The app runs it and sends the result back.

</details>

### Q2. Does the LLM execute the tool itself?

<details><summary>👀 Check answer</summary>

No. It only requests the call. The application executes it.

</details>

### Q3. What does the model know about a tool?

<details><summary>👀 Check answer</summary>

Its name, description and parameters, not its implementation. So a clear description matters.

</details>

### Q4. What is an AI agent?

<details><summary>👀 Check answer</summary>

An LLM that works toward a goal by choosing tools, observing the results and repeating until the goal is done.

</details>

### Q5. Agent vs workflow? When would you pick each?

<details><summary>👀 Check answer</summary>

A workflow has steps fixed in code; an agent decides the steps itself. Pick a workflow when the steps are known and must be predictable, an agent when they vary by request.

</details>

### Q6. How do you make an agent safe?

<details><summary>👀 Check answer</summary>

Give only the tools it needs, sandbox its environment, validate tool inputs in code, and require human approval for risky or irreversible actions.

</details>

### Q7. Why not just prompt the model to return JSON?

<details><summary>👀 Check answer</summary>

It may add extra text or use wrong values. Structured output or tool schemas hold it to a defined contract, and the app should still validate it.

</details>

### Q8. Explain "tool = capability + permission".

<details><summary>👀 Check answer</summary>

Exposing a function gives the model the ability to **change something**. A "run any shell command" tool can reach files, secrets and the network, so start with narrow tools (read, write, list) and limit where they act.

</details>

### Q9. The model asks for `../../secret.txt`. What do you do?

<details><summary>👀 Check answer</summary>

Resolve the path against the workspace and reject it if it is outside (path traversal check). The model proposes, the code enforces.

</details>

### Q10. How many model calls does one tool-using request take?

<details><summary>👀 Check answer</summary>

At least two: one where the model asks for the tool, and one after the result returns. Multi-step tasks take more, in a loop of think, act, observe.

</details>

### Q11. Why does a tool's description matter?

<details><summary>👀 Check answer</summary>

The model chooses tools only from name, description and parameters. A vague or wrong description leads to the wrong tool or wrong arguments.

</details>

### Q12. When do you require human approval?

<details><summary>👀 Check answer</summary>

For tools with serious or irreversible effects: payments and refunds, deletions, security changes. The agent pauses and a person approves or rejects.

</details>

---

[📖 Back to the notes](../Notes.md)
