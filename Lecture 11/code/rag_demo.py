"""Offline RAG (Retrieval-Augmented Generation) demo using Python standard library only.

Demonstrates the exact concepts from Lecture 11 (matching the class OpenAI + Pinecone code):
  1. Overlapping chunking (so facts aren't split across boundaries)
  2. Deterministic SHA-256 IDs (idempotent re-ingestion)
  3. Namespace-scoped vector store with metadata (`source`, `chunk`, `text`)
  4. Query embedding + cosine similarity + top_k retrieval + score threshold
  5. Strict grounding prompt assembly (answers ONLY from retrieved context, or refuses)
"""

import hashlib
import json
import math
from pathlib import Path
import re

CHUNK_WORDS = 26
OVERLAP_WORDS = 8
TOP_K = 2
MIN_SCORE = 0.25
NAMESPACE = "policies"

STOP_WORDS = {
    "a", "an", "and", "are", "be", "can", "do", "for", "from", "how",
    "i", "if", "in", "is", "it", "my", "of", "on", "or", "the", "to",
    "what", "when", "with", "within",
}


def tokenize_words(text: str) -> list[str]:
    return [w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP_WORDS]


def chunk_with_overlap(text: str, chunk_words: int = CHUNK_WORDS, overlap: int = OVERLAP_WORDS) -> list[str]:
    """Split text into overlapping word chunks so boundary facts stay intact."""
    words = text.split()
    chunks: list[str] = []
    step = max(1, chunk_words - overlap)
    for start in range(0, len(words), step):
        piece = " ".join(words[start : start + chunk_words]).strip()
        if piece:
            chunks.append(piece)
        if start + chunk_words >= len(words):
            break
    return chunks


def stable_id(source: str, chunk_num: int, text: str) -> str:
    """Deterministic SHA-256 ID so re-ingesting overwrites instead of duplicating."""
    raw = f"{source}:{chunk_num}:{text}"
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:16]


class TinyTfEmbedder:
    """Offline bag-of-words stand-in for an embedding model (swap for OpenAI embeddings)."""

    def __init__(self) -> None:
        self.vocab: dict[str, int] = {}

    def fit(self, texts: list[str]) -> None:
        for t in texts:
            for w in tokenize_words(t):
                if w not in self.vocab:
                    self.vocab[w] = len(self.vocab)

    def embed(self, text: str) -> list[float]:
        vec = [0.0] * len(self.vocab)
        for w in tokenize_words(text):
            idx = self.vocab.get(w)
            if idx is not None:
                vec[idx] += 1.0
        return vec


def cosine_similarity(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    if na == 0.0 or nb == 0.0:
        return 0.0
    return dot / (na * nb)


class InMemoryVectorStore:
    """Minimal stand-in for Pinecone: namespace -> id -> {values, metadata}."""

    def __init__(self) -> None:
        self.namespaces: dict[str, dict[str, dict]] = {}

    def upsert(self, records: list[dict], namespace: str) -> None:
        ns = self.namespaces.setdefault(namespace, {})
        for rec in records:
            ns[rec["id"]] = {"values": rec["values"], "metadata": rec["metadata"]}

    def query(self, vector: list[float], top_k: int, namespace: str) -> list[dict]:
        ns = self.namespaces.get(namespace, {})
        scored = [
            {"id": rid, "score": cosine_similarity(vector, item["values"]), "metadata": item["metadata"]}
            for rid, item in ns.items()
        ]
        scored.sort(key=lambda r: r["score"], reverse=True)
        return scored[:top_k]


def build_rag_prompt(question: str, matches: list[dict]) -> str:
    context = "\n\n".join(
        f"[{m['metadata']['source']} #{m['metadata']['chunk']}] {m['metadata']['text']}"
        for m in matches
    )
    return (
        "You are an AI customer support assistant.\n"
        "Answer ONLY using the company information below.\n"
        'If unavailable, say: "I don\'t have that information in the company documents."\n\n'
        f"COMPANY INFORMATION\n{context}\n\n"
        f"QUESTION: {question}"
    )


def answer_query(question: str, embedder: TinyTfEmbedder, store: InMemoryVectorStore) -> None:
    print(f"\nQ: {question}")
    q_vec = embedder.embed(question)
    hits = [h for h in store.query(q_vec, top_k=TOP_K, namespace=NAMESPACE) if h["score"] >= MIN_SCORE]

    if not hits:
        print('A: I don\'t have that information in the company documents. (no chunk passed MIN_SCORE)')
        return

    print("Retrieved chunks:")
    for h in hits:
        print(f"  - [{h['metadata']['source']} #{h['metadata']['chunk']}] score={h['score']:.3f} | {h['metadata']['text']}")
    prompt = build_rag_prompt(question, hits)
    print(f"Prompt assembled ({len(prompt)} chars) -> ready for LLM generation.")


def main() -> None:
    docs = json.loads(Path(__file__).with_name("policies.json").read_text(encoding="utf-8"))

    # --- Phase 1: Ingestion (offline) ---
    chunks: list[dict] = []
    for doc in docs:
        for num, chunk_text in enumerate(chunk_with_overlap(doc["text"])):
            chunks.append({
                "id": stable_id(doc["source"], num, chunk_text),
                "text": chunk_text,
                "metadata": {"source": doc["source"], "chunk": num, "text": chunk_text},
            })

    embedder = TinyTfEmbedder()
    embedder.fit([c["text"] for c in chunks])

    store = InMemoryVectorStore()
    records = [{"id": c["id"], "values": embedder.embed(c["text"]), "metadata": c["metadata"]} for c in chunks]
    store.upsert(records, namespace=NAMESPACE)
    # Re-ingest once more to prove deterministic SHA-256 IDs don't duplicate!
    store.upsert(records, namespace=NAMESPACE)
    print(f"Ingested {len(store.namespaces[NAMESPACE])} unique chunks into namespace '{NAMESPACE}' (idempotent).")

    # --- Phase 2: Query (runtime) ---
    answer_query("What is the refund window for clothing items?", embedder, store)
    answer_query("How long does a UPI refund take to settle?", embedder, store)
    answer_query("Do you offer a corporate astronaut discount on Mars?", embedder, store)


if __name__ == "__main__":
    main()
