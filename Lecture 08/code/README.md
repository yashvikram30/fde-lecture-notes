# Lecture 08 code: movie recommender with embeddings

No API key or third-party packages needed.

```bash
python3 movie_recommender.py
```

| File | What it shows |
|---|---|
| `movies.json` | Small catalog of 11 movies (`title`, `description`) |
| `movie_recommender.py` | Full **Represent → Store → Compare → Rank** pipeline for both semantic search and similar-movie recommendations |

## Using a real embedding model

`SimpleConceptEmbedder` is a tiny offline stand-in that maps words to concept groups so you can run the demo immediately. To use real semantic embeddings (e.g. OpenAI `text-embedding-3-small`), replace `embed(text)` with your provider's embedding API call — the rest of `MovieService` (`initialize_movies`, `search`, `similar_movies`, `cosine_similarity`, `_rank`) stays identical.
