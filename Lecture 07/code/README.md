# Lecture 07 code: embeddings from scratch

Runs offline with only `numpy`.

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python embeddings_demo.py
```

| Part | What it shows |
|---|---|
| 1 | Hand-made movie vectors, Euclidean vs cosine |
| 2 | A bad representation (letters in the title) gives bad similarity |
| 3 | A tiny model learns king ≈ queen from context, starting from random vectors |
