"""The summarizer as your own API: POST /api/summarize"""
import importlib

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# The file name starts with a number, so a normal "import" does not work
summarize = importlib.import_module("2_summarize").summarize

app = FastAPI()


class SummarizeRequest(BaseModel):
    text: str


@app.post("/api/summarize")
def summarize_endpoint(request: SummarizeRequest):
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="text is required")
    return {"summary": summarize(request.text)}
