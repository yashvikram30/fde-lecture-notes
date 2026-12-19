# Lecture 06 code: streaming in Python

No API key needed. A fake provider "types" a reply token by token.

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python stream_demo.py        # compares waiting vs streaming
uvicorn server:app --port 8000
curl -N -X POST localhost:8000/chat -d "hello"   # -N: do not buffer in curl
```

| File | What it shows |
|---|---|
| `stream_demo.py` | Time to first token vs total time; one chunk to the user **and** a buffer; one assistant message saved |
| `chat_service.py` | Fake provider and the service (yield each chunk, buffer it, save one message) |
| `server.py` | The same service behind a streamed HTTP response (FastAPI) |

To use a real model, replace `fake_provider` with the provider's streaming call (for OpenAI: `stream=True` and read `response.output_text.delta` events).
