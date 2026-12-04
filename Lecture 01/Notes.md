# Lecture 01: Forward Deployed Engineering + GenAI Foundations

**The lecture in one line:** an LLM is one part of a solution. The engineer's job is to find the real problem and build the system around the model.

1. [The FDE mindset](#1-the-fde-mindset)
2. [Rules → Machine Learning](#2-rules--machine-learning)
3. [Neural networks](#3-neural-networks)
4. [Language models → GPT](#4-language-models--gpt)
5. [Revision sheet](#5-revision-sheet)

---

## 1. The FDE mindset

**Running example:** an e-commerce company gets 50,000 support requests a day and says, "We want an AI chatbot."

> **A request is not a requirement.** "Chatbot" is a proposed solution.
> The requirement: **resolve customer problems faster, without losing accuracy or trust.**

### Three attempts

| Attempt | How it works | Where it fails |
|---|---|---|
| 1. Rules | `if "refund" → show refund policy` | People phrase one question in endless ways ("Where is my order?", "Mera parcel nahi aaya") |
| 2. ML classifier | Learns message → category | Knows it is a "Refund", but cannot check eligibility or issue it |
| 3. General LLM | Understands and writes replies | Can be confidently wrong: says 30-day return when policy is 7 |

### Two traps with LLMs

**Trap 1: it does not know your company.** No policies, orders or payment records unless you provide them.

```
question + policy + order details + chat history → LLM → grounded answer
```

**Trap 2: saying is not doing.** "Your order is cancelled" cancels nothing.

```
request → LLM picks action → app validates → API call → DB update → confirmed reply
```

Questions you must then answer: Is the user allowed? What if the API fails or the order ID is wrong? When does a human approve? What are the cost and latency?

### What an FDE is

> A software engineer who works **closely with a customer**, understands the real problem, builds a solution around their real systems, and **takes it to production**.

- **Forward:** near one customer's problem, not building a general platform for many.
- **Deployed:** placed where the problem is. It does not only mean "deployed to a server".

**FDE workflow:** problem → current workflow → constraints → design → integrate → evaluate → production

---

## 2. Rules → Machine Learning

### Origins
| When | What |
|---|---|
| 1950 | Alan Turing asks "Can machines think?" The **Turing Test**: can a human judge tell machine from human by text? |
| 1956 | Dartmouth workshop. The term **Artificial Intelligence** (McCarthy; proposed 1955) |
| 1960s | **ELIZA**, an early chatbot |

**Nesting:** AI ⊃ Machine Learning ⊃ Deep Learning. LLMs are one kind of AI, not all of it.

**Normal programs** work when input, steps and expected output are all clearly defined. Human intelligence is not like that.

### Rule-based (symbolic) AI
Humans write the knowledge. Three parts:

- **Facts:** order is damaged, delivered 3 days ago, returnable
- **Rules:** if damaged AND within 7 days AND returnable → replacement
- **Inference:** apply rules to facts

**The hard part is not the rule.** It is turning "I got this sometime last week, can I send it back?" into facts.

**ELIZA's lesson:** it turned "I am X" into "Why are you X?". It felt understanding but was templates. **Fluent ≠ correct.**

### Machine learning
Instead of writing rules, give examples (how you learn what a dog is).

```
Programming:  input + rules          → output
ML training:  inputs + right answers → model
ML use:       new input + model      → prediction
```

- **Supervised:** examples have labels (spam / not spam)
- **Unsupervised:** no labels, the system finds groups (delivery, payment, quality)
- **Caveat:** bad, biased or old data gives a bad model. ML does not discover truth.

### Three words to get right
| Word | Meaning |
|---|---|
| **Model** | Maps input → output using learned parameters |
| **Training** | Examples → outputs → score → adjust parameters → repeat |
| **Inference** | Using the trained model. Every LLM API call is this |

> **A prompt does not train the model.** It affects the current response; the parameters stay the same.

---

## 3. Neural networks

**Problem with classic ML:** humans had to hand-pick the features (edges, keywords, word counts). This is **feature engineering**. It is slow, misses patterns and does not transfer between tasks.

**A neuron:** is this support ticket urgent?

```
x1 = says "urgent"      x2 = payment failed
x3 = contacted often    x4 = locked out

z = x1·w1 + x2·w2 + x3·w3 + x4·w4  →  activation  →  output
```

**Weight = how much an input matters.** Training learns the weights.

- **Network:** input layer → hidden layers → output layer
- **Representation learning:** the network works out useful features itself. This is deep learning's big strength.
- **CNNs:** images (faces, objects, self-driving)
- **RNNs / LSTMs:** text and sequences

---

## 4. Language models → GPT

### Why language is hard
| Problem | Example |
|---|---|
| Same word, different meaning | river **bank** / money **bank** |
| Different words, same meaning | "Where is my order?" / "Track my package" |
| Word order | dog chased man / man chased dog |
| Negation and sarcasm | "did **not** receive" / "Amazing service, 3 weeks late" |
| References | "laptop on the table because **it** was heavy" |

Also, language is **productive**: new sentences appear constantly, so memorising fails.

**Language model:** estimates what text is likely next, given the context.

### The ladder (each step fixes the one before)

**① N-grams: count words**
Text: "I like machine learning. I like Java programming. Students like machine learning."
`P(machine | like) = 2/3`, `P(Java | like) = 1/3`

- Unigram, bigram, trigram = 1, 2, 3 words
- A bigram predicts from 1 previous word, a trigram from 2
- ❌ Very short context
- ❌ **Sparsity:** most word sequences never appear in the data
- ❌ No idea that "buyer" ≈ "customer"

**② RNNs: read one word at a time**
Each word updates a running memory (state).

- ✅ Keeps word order
- ❌ **Information bottleneck:** everything is squeezed into that state, so early details fade
- ❌ **Long-range dependencies:** "The laptop that … [many words] … was damaged"

**③ Attention: look at what is relevant**
Each word asks: *which other words help me right now?*

"The animal did not cross the street because **it** was tired."
`it` → animal (high), tired (high), street (low)

These patterns are **learned**, not hand-written rules.

**④ Transformers** (2017, *Attention Is All You Need*)
Attention is the core mechanism. This is the base of modern LLMs: ChatGPT, Gemini, Grok.

> **Attention does not give** truth, current information, private data or the ability to act.

### GPT
| Letter | Meaning |
|---|---|
| **G**enerative | Creates output by **predicting the next token, again and again** |
| **P**re-trained | Trained on huge data first, then reused for many tasks |
| **T**ransformer | The architecture (decoder-style) |

ChatGPT launched in late 2022.

---

## 5. Revision sheet

### Memory chain
**Rules → ML → Deep Learning → N-grams → RNN → Attention → Transformer → GPT**

| Step | Remember it as | Limit |
|---|---|---|
| Rules | Humans write it | Too many variations |
| ML | Learns from examples | Humans pick features |
| Deep learning | Learns the features | Language needs context |
| N-grams | Counts words | Short memory, sparsity |
| RNN | Reads in order | Forgets far-back words |
| Transformer | Attends to what matters | Still not truth or action |

### The production system
```
Customer → Application → LLM
                          + company knowledge   + customer data
                          + business APIs       + validation rules
                          + security            + human oversight
```

### Five lines to keep
1. Find the requirement behind the request.
2. Fluent is not the same as correct.
3. Generating text is not performing an action.
4. A prompt is not training.
5. The LLM is a component, not the product.

### Test yourself (answer before opening)

<details><summary>Why did the ML classifier not solve support?</summary>It only labels the message. It cannot check, decide or act.</details>

<details><summary>Training vs inference?</summary>Training changes parameters. Inference uses them.</details>

<details><summary>What problem did attention solve?</summary>Connecting distant, relevant words, which RNNs lost in their compressed state.</details>

<details><summary>What does GPT stand for?</summary>Generative Pre-trained Transformer.</details>

<details><summary>A bot says "refund done". What must be true?</summary>The app validated the request, the API ran, the database updated and the result was confirmed.</details>
