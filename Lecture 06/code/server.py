"""The same service as a streamed HTTP endpoint.  Run: uvicorn server:app --port 8000"""
from fastapi import FastAPI, Request
from fastapi.responses import StreamingResponse

from chat_service import ChatService

app = FastAPI()
service = ChatService()   # shared on purpose for the demo; real apps need per-user history


@app.post("/chat")
async def chat(request: Request):
    message = (await request.body()).decode()
    return StreamingResponse(service.chat(message), media_type="text/plain")
