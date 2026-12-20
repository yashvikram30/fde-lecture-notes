"""Embeddings from first principles. Needs only numpy."""
import numpy as np


def euclid(a, b):
    return float(np.linalg.norm(np.array(a) - np.array(b)))


def cosine(a, b):
    a, b = np.array(a, dtype=float), np.array(b, dtype=float)
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))


# 1. Hand-made vectors: [action, comedy]
print("== 1. hand-made vectors [action, comedy]")
movies = {"Batman": [9, 1], "Avengers": [10, 7], "Titanic": [2, 1], "Hera Pheri": [2, 10]}
for name in ("Avengers", "Titanic", "Hera Pheri"):
    print(f"Batman vs {name:<10} euclid={euclid(movies['Batman'], movies[name]):5.2f}  cosine={cosine(movies['Batman'], movies[name]):.2f}")
print("note: cosine ignores size, so low-key Titanic [2,1] points the same way as Batman [9,1]")
print("users [9,1] vs [90,10]  euclid=%.1f  cosine=%.2f  <- same taste, far apart by distance" % (euclid([9, 1], [90, 10]), cosine([9, 1], [90, 10])))

# 2. Bad representation, correct maths, useless result
print("\n== 2. bad features: [letters in title, release month]")
bad = {"Batman": [6, 6], "Titanic": [7, 12], "Superman": [8, 12]}
print("Batman vs Titanic  :", round(euclid(bad["Batman"], bad["Titanic"]), 2))
print("Batman vs Superman :", round(euclid(bad["Batman"], bad["Superman"]), 2), "<- Batman is nearer Titanic than Superman: the maths works, the features are meaningless")

# 3. Learn embeddings: predict a neighbouring word, starting from random vectors
print("\n== 3. learn embeddings from context (skip-gram, tiny)")
sentences = [
    "the king wears a crown", "the queen wears a crown",
    "the king lives in a palace", "the queen lives in a palace",
    "i ate a banana", "i ate an apple",
    "the banana is a fruit", "the apple is a fruit",
]
words = sorted({w for s in sentences for w in s.split()})
idx = {w: i for i, w in enumerate(words)}
V, D = len(words), 8
rng = np.random.default_rng(0)
E = rng.normal(0, 0.5, (V, D))     # embedding table (random at the start)
W = rng.normal(0, 0.5, (D, V))     # output layer
pairs = []                          # (word, neighbour) within distance 2
for s in sentences:
    t = s.split()
    for i, w in enumerate(t):
        for j in range(max(0, i - 2), min(len(t), i + 3)):
            if i != j:
                pairs.append((idx[w], idx[t[j]]))


def show(title):
    print(title, "king~queen=%.2f  banana~apple=%.2f  king~banana=%.2f" % (
        cosine(E[idx["king"]], E[idx["queen"]]),
        cosine(E[idx["banana"]], E[idx["apple"]]),
        cosine(E[idx["king"]], E[idx["banana"]]),
    ))


show("before training:")
lr = 0.05
for epoch in range(600):
    for w, c in pairs:
        h = E[w]
        logits = h @ W
        p = np.exp(logits - logits.max())
        p /= p.sum()
        p[c] -= 1                   # gradient of the loss at the logits
        gh = W @ p
        W -= lr * np.outer(h, p)
        E[w] -= lr * gh
show("after training: ")
