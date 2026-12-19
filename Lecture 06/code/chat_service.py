"""Fake provider + chat service, shared by the demo and the server."""
import asyncio

REPLY = "Spring Boot makes building Java applications much easier."


async def fake_provider(text: str, delay: float = 0.3):
    """Pretend model: 1 s to read the input, then one word at a time."""
    await asyncio.sleep(1.0)                 # input processing
    for word in text.split(" "):
        await asyncio.sleep(delay)           # generation
        yield word + " "


class ChatService:
    def __init__(self):
        self.history = []                    # one list = demo only, not multi-user safe

    async def chat(self, message: str):
        self.history.append({"role": "user", "content": message})
        buffer = ""
        async for delta in fake_provider(REPLY):
            buffer += delta                  # remember it
            yield delta                      # send it on right away
        self.history.append({"role": "assistant", "content": buffer.strip()})
