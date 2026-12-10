# 🐍 Lecture 03 code

## Setup (once)

```bash
cd "Lecture 03/code"
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export OPENAI_API_KEY="your-key"
```

API calls cost money. To use a different model: `export OPENAI_MODEL="model-name"`.

## Run, in order

| Step | Command | Shows |
|---|---|---|
| 1 | `python 1_raw_request.py` | The raw HTTP request |
| 2 | `python 2_summarize.py` | The same with the library |
| 3 | `uvicorn 3_api:app --reload` | Your own API |

For step 3, in a second terminal:

```bash
curl -X POST http://127.0.0.1:8000/api/summarize \
  -H "Content-Type: application/json" \
  -d '{"text": "Payment was deducted but my order is still processing."}'
```
