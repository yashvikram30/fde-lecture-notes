# 🚀 Lecture 01: FDE + GenAI Foundations

> [!IMPORTANT]
> **The whole lecture in one line:** the LLM is only one part. Your job is to find the real problem and build the system around the model.

| Part | Question it answers | Read time |
|---|---|---|
| [🎯 1. FDE mindset](#-1-the-fde-mindset) | What is the job? | 4 min |
| [⚙️ 2. Rules → ML](#️-2-rules--machine-learning) | How did machines start learning? | 4 min |
| [🧠 3. Neural networks](#-3-neural-networks) | Who picks the features? | 2 min |
| [💬 4. Language → GPT](#-4-language-models--gpt) | How did we get to ChatGPT? | 5 min |
| [🔁 5. Revision](#-5-revision) | Do I remember it? | 3 min |

---

## 🎯 1. The FDE mindset

🛒 **The story:** an online store gets **50,000 support requests a day** and says, *"We want an AI chatbot."*

| 🗣️ What they asked for | ✅ What they need |
|---|---|
| "An AI chatbot" | Solve customer problems **faster**, without losing **accuracy** or **trust** |

> [!TIP]
> 🪝 **Hook:** a request is a *guess at the solution*. A requirement is the *problem*.

### Three attempts

```mermaid
flowchart LR
    A["1️⃣ Rules"] -- "too many phrasings" --> B["2️⃣ ML classifier"]
    B -- "labels, but cannot act" --> C["3️⃣ General LLM"]
    C -- "confident, can be wrong" --> D["✅ Engineered system"]
```

- **Rules:** `if "refund" → show policy`. Breaks on *"Mera parcel nahi aaya"*.
- **Classifier:** says "this is a Refund". Cannot check eligibility or issue it.
- **LLM:** says "30-day returns!" when the policy is **7 days**.

### ⚠️ Two traps

> [!WARNING]
> **Trap 1: the LLM does not know your company.** No policy, orders or payments unless you give them.
>
> **Trap 2: saying is not doing.** *"Your order is cancelled"* cancels nothing.

What a real cancellation looks like:

```mermaid
flowchart LR
    A[Request] --> B[LLM picks action] --> C{App validates} --> D[API call] --> E[(DB update)] --> F[Confirmed reply]
```

Ask before shipping: Is the user allowed? What if the API fails? Wrong order ID? When does a human approve? Cost? Latency?

### 👷 What is an FDE?

> A software engineer who works **closely with a customer**, understands the real problem, builds around their real systems, and **takes it to production**.

- **Forward** = close to one customer's problem
- **Deployed** = placed where the problem is (more than "put on a server")

**Workflow:** problem → current process → constraints → design → integrate → evaluate → production

---

## ⚙️ 2. Rules → Machine Learning

### 🕰️ Timeline

```mermaid
flowchart LR
    A["1950<br/>Turing: can machines think?"] --> B["1956<br/>Dartmouth: 'Artificial Intelligence'"] --> C["1960s<br/>ELIZA chatbot"]
```

- **Turing Test:** can a human judge tell machine from human, using only text?
- **McCarthy** and others coined "AI" in the 1955 proposal for the 1956 workshop.
- **Nesting:** AI ⊃ Machine Learning ⊃ Deep Learning. LLMs are only one kind of AI.

### 📏 Rule-based (symbolic) AI

Normal programs work when input, steps and output are clearly defined. Rule-based AI has three parts:

| Part | Example |
|---|---|
| **Facts** | Damaged, delivered 3 days ago, returnable |
| **Rules** | Damaged AND ≤ 7 days AND returnable → replace |
| **Inference** | Apply the rules to the facts |

**The hard part is not the rule.** It is turning *"I got this sometime last week, can I send it back?"* into facts.

> [!NOTE]
> 🤖 **ELIZA** turned *"I am X"* into *"Why are you X?"*. It felt understanding, but was templates. **Fluent ≠ correct.**

### 📚 Machine learning

Don't write the rules. **Show examples**, the way a child learns what a dog is.

| Mode | You give | You get |
|---|---|---|
| Normal programming | input + **rules** | output |
| ML training | input + **right answers** | model |
| ML use | new input + model | prediction |

- 🏷️ **Supervised:** labelled examples (spam / not spam)
- 🧩 **Unsupervised:** no labels, finds groups (delivery, payment, quality)
- 🗑️ **Bad, biased or old data → bad model.** ML does not discover truth.

### 🆚 Supervised vs unsupervised vs reinforcement

| | Supervised | Unsupervised | Reinforcement |
|---|---|---|---|
| **You give** | Labelled data (has answers) | Unlabelled data (no answers) | An environment + rewards |
| **It learns** | To predict the label | Groups and structure | Actions that earn the most reward |
| **Example** | spam / not spam | cluster 1M support messages | game-playing bot |

- **Supervised has two jobs:** **classification** predicts a category (will cancel: yes/no); **regression** predicts a number (house price).
- **Unsupervised does not classify.** Clustering makes unnamed groups and a human names them. It also does anomaly detection and compression.
- **Reinforcement** *(beyond the lecture)*: the reward says how good the result was, not what the right action was. **RLHF** uses human rankings to tune chat models.

> [!TIP]
> 🪝 **Hook:** supervised = answer key · unsupervised = sorting a messy drawer · reinforcement = training a dog with treats.

### 🔑 Three words to get right

| Word | Plain meaning | Think of it as |
|---|---|---|
| **Model** | Maps input → output using learned parameters | The brain |
| **Training** | Guess → score → adjust parameters → repeat | Studying |
| **Inference** | Using the trained model (every LLM API call) | Taking the exam |

> [!CAUTION]
> **A prompt does not train the model.** It changes this answer, not the parameters.

---

## 🧠 3. Neural networks

**The pain:** in classic ML, humans hand-picked what to look at (edges, keywords, word counts). This is **feature engineering**: slow, misses patterns, rarely transfers.

### One neuron: is this ticket urgent?

```mermaid
flowchart LR
    x1["says 'urgent'"] -- w1 --> S(("weighted<br/>sum"))
    x2["payment failed"] -- w2 --> S
    x3["contacted often"] -- w3 --> S
    x4["locked out"] -- w4 --> S
    S --> A[activation] --> O["urgent?"]
```

`z = x1·w1 + x2·w2 + x3·w3 + x4·w4`

> [!TIP]
> 🪝 **Weight = how much an input matters.** Training finds the weights.

- **Network:** input layer → hidden layers → output layer
- ⭐ **Representation learning:** the network works out useful features itself
- 🖼️ **CNNs** for images · 📝 **RNNs / LSTMs** for text

---

## 💬 4. Language models → GPT

### 😵 Why language is hard

| Problem | Example |
|---|---|
| Same word, new meaning | river **bank** / money **bank** |
| New words, same meaning | "Where is my order?" / "Track my package" |
| Word order | dog chased man / man chased dog |
| Negation, sarcasm | "did **not** receive" / "Amazing service, 3 weeks late" |
| References | "laptop on the table because **it** was heavy" |
| Endless new sentences | memorising cannot work |

**Language model:** guesses what text is likely next, from context.

### 🪜 The ladder: each step fixes the one before

#### Step 1: N-grams (count words)

*"I like machine learning. I like Java programming. Students like machine learning."*

After **like**: `machine` = 2/3, `Java` = 1/3

- Unigram, bigram, trigram = 1, 2, 3 words. A trigram model predicts from the previous 2.
- ❌ Tiny context
- ❌ **Sparsity:** most word sequences are never seen
- ❌ Cannot tell that "buyer" ≈ "customer"

#### Step 2: RNNs (read in order)

Reads one word at a time and updates a running memory.

- ✅ Keeps word order
- ❌ **Bottleneck:** everything squeezed into one memory, early details fade
- ❌ **Long-range dependency:** *"The laptop that … (many words) … was damaged"*

#### Step 3: Attention (look at what matters)

Each word asks: **"Which other words help me right now?"**

*"The animal did not cross the street because **it** was tired."*

| "it" looks at | Relevance |
|---|---|
| animal | 🟩🟩🟩 high |
| tired | 🟩🟩🟩 high |
| street | 🟩 low |

These patterns are **learned**, not hand-written.

#### Step 4: Transformers (2017, *Attention Is All You Need*)

Attention becomes the core. This powers ChatGPT, Gemini, Grok.

> [!WARNING]
> **Attention does not give** truth, fresh information, private data or the power to act.

### ✨ GPT

| | Stands for | Meaning |
|---|---|---|
| **G** | Generative | Predicts the **next token, again and again** |
| **P** | Pre-trained | Learned from huge data first, reused for many tasks |
| **T** | Transformer | The architecture (decoder-style) |

ChatGPT launched in late 2022.

---

## 🔁 5. Revision

### 🧵 The memory chain

| Step | Remember it as | Its limit |
|---|---|---|
| 📏 Rules | Humans write it | Too many variations |
| 📚 ML | Learns from examples | Humans pick features |
| 🧠 Deep learning | Learns the features | Language needs context |
| 🔢 N-grams | Counts words | Short memory, sparsity |
| 🔄 RNN | Reads in order | Forgets far-back words |
| ⚡ Transformer | Attends to what matters | Still not truth or action |

### 🏗️ The production system

```mermaid
flowchart TD
    C[Customer] --> A[Application] --> L[LLM]
    K[Company knowledge] --> A
    D[Customer data] --> A
    P[Business APIs] <--> A
    V[Validation + security] --> A
    H[Human oversight] --> A
```

### 📌 Five lines to keep

1. Find the **requirement** behind the request.
2. **Fluent** is not correct.
3. **Saying** is not doing.
4. A **prompt** is not training.
5. The LLM is a **component**, not the product.

### 🧪 Test yourself

Say the answer out loud, then click.

<details><summary><b>Q1.</b> Why did the ML classifier not solve support?</summary><br>It only labels the message. It cannot check, decide or act.</details>

<details><summary><b>Q2.</b> Training vs inference?</summary><br>Training changes parameters. Inference uses them.</details>

<details><summary><b>Q3.</b> What problem did attention solve?</summary><br>Connecting distant, relevant words that RNNs lost in their compressed memory.</details>

<details><summary><b>Q4.</b> What does GPT stand for?</summary><br>Generative Pre-trained Transformer.</details>

<details><summary><b>Q5.</b> A bot says "refund done". What must be true?</summary><br>The app validated the request, the API ran, the database updated and the result was confirmed.</details>

> [!TIP]
> 📅 **Spaced repetition:** retake this test tomorrow, in 3 days and in 7 days.
