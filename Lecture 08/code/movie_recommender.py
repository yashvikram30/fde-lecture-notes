"""Offline movie recommender demonstrating: REPRESENT -> STORE -> COMPARE -> RANK.

No API key or third-party packages required. Swap `SimpleConceptEmbedder` for a real
embedding model (e.g. OpenAI `text-embedding-3-small`) to get full semantic quality.
"""

from dataclasses import dataclass
import json
import math
from pathlib import Path
import re


CONCEPT_GROUPS = {
    "space": {"space", "astronaut", "astronauts", "mars", "planet", "wormhole", "satellite", "alien", "spacecraft", "cosmic", "universe", "earth"},
    "survival": {"survive", "survival", "stranded", "alone", "alive", "fight", "disaster", "return", "safely", "far", "stay"},
    "sci_fi": {"science", "ingenuity", "time", "dreams", "dream", "mind", "thief", "communicate", "linguist", "military", "humanity"},
    "romance": {"love", "lovers", "romance", "couple", "heartfelt", "passionate", "voyage", "ship", "social", "separated", "rekindles"},
    "mystery": {"detective", "murder", "murders", "crime", "crimes", "investigate", "investigates", "mysterious", "suspects", "lying", "mansion", "london"},
    "superhero": {"superhero", "superheroes", "masked", "vigilante", "gotham", "city", "villain", "criminal", "justice", "defends", "mastermind", "defeat"},
    "drama": {"person", "man", "woman", "team", "home", "story", "conflict", "limits", "secrets", "mission"},
}


class SimpleConceptEmbedder:
    """Tiny offline stand-in for an embedding model.

    Maps text to a fixed-size vector over CONCEPT_GROUPS so related phrasings
    like "stay alive far from Earth" and "stranded astronaut on Mars" score high
    even with different exact words.
    """

    def __init__(self, groups: dict[str, set[str]] = CONCEPT_GROUPS) -> None:
        self.groups = list(groups.values())

    def embed(self, text: str) -> list[float]:
        words = re.findall(r"[a-z]+", text.lower())
        counts = [float(sum(1 for w in words if w in group)) for group in self.groups]
        # Subtle L2 normalization is optional since cosine_similarity normalizes anyway.
        return counts


@dataclass
class Movie:
    title: str
    description: str
    embedding: list[float]


@dataclass
class MovieMatch:
    title: str
    description: str
    score: float


def cosine_similarity(a: list[float], b: list[float]) -> float:
    dot_product = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    if norm_a == 0.0 or norm_b == 0.0:
        return 0.0
    return dot_product / (norm_a * norm_b)


class MovieService:
    def __init__(self, embedder: SimpleConceptEmbedder) -> None:
        self.embedder = embedder
        self.movies: list[Movie] = []

    def initialize_movies(self, json_path: Path) -> None:
        """Phase 1 (precomputation): REPRESENT and STORE each movie once."""
        data = json.loads(json_path.read_text(encoding="utf-8"))
        for item in data:
            embedding = self.embedder.embed(item["description"])
            self.movies.append(Movie(item["title"], item["description"], embedding))
        print(f"Precomputed embeddings for {len(self.movies)} movies.")

    def search(self, query: str, top_k: int = 3) -> list[MovieMatch]:
        """Feature 1 — Semantic search: query vector vs all movie vectors."""
        query_vector = self.embedder.embed(query)
        matches = [
            MovieMatch(movie.title, movie.description, cosine_similarity(query_vector, movie.embedding))
            for movie in self.movies
        ]
        return self._rank(matches, top_k)

    def similar_movies(self, title: str, top_k: int = 3) -> list[MovieMatch]:
        """Feature 2 — Content-based recommendation: movie vector vs other movie vectors."""
        selected = self._find_movie(title)
        matches = [
            MovieMatch(movie.title, movie.description, cosine_similarity(selected.embedding, movie.embedding))
            for movie in self.movies
            if movie.title.lower() != title.lower()
        ]
        return self._rank(matches, top_k)

    def _find_movie(self, title: str) -> Movie:
        for movie in self.movies:
            if movie.title.lower() == title.lower():
                return movie
        raise ValueError(f"Movie not found: {title}")

    @staticmethod
    def _rank(matches: list[MovieMatch], top_k: int) -> list[MovieMatch]:
        matches.sort(key=lambda m: m.score, reverse=True)
        return matches[:top_k]


def print_results(heading: str, results: list[MovieMatch]) -> None:
    print(f"\n{heading}")
    print("-" * len(heading))
    for i, match in enumerate(results, start=1):
        print(f"{i}. {match.title:<18} score={match.score:.3f} | {match.description}")


def main() -> None:
    catalog = Path(__file__).with_name("movies.json")
    service = MovieService(SimpleConceptEmbedder())
    service.initialize_movies(catalog)

    query = "I want a story about a person trying to stay alive far away from Earth"
    print_results(f'Semantic search: "{query}"', service.search(query, top_k=3))

    query_2 = "A detective solving a dark murder mystery"
    print_results(f'Semantic search: "{query_2}"', service.search(query_2, top_k=3))

    print_results('Similar movies to "Interstellar"', service.similar_movies("Interstellar", top_k=3))
    print_results('Similar movies to "Titanic"', service.similar_movies("Titanic", top_k=3))


if __name__ == "__main__":
    main()
