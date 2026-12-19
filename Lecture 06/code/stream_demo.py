"""Streaming demo with a fake provider (no API key).

Shows three ideas from the lecture:
1. Time to first token (TTFT) is low when streaming, total time is the same.
2. Each chunk goes to the user AND into a buffer.
3. History gets ONE assistant message, saved when the stream ends.
"""
import asyncio
import time

from chat_service import ChatService


async def without_streaming(service):
    start = time.perf_counter()
    parts = [d async for d in service.chat("Explain Spring Boot")]   # collects everything
    print(f"[no streaming] first output at {time.perf_counter() - start:.1f}s: {''.join(parts)}")


async def with_streaming(service):
    start, first = time.perf_counter(), None
    async for delta in service.chat("Explain Spring Boot"):
        if first is None:
            first = time.perf_counter() - start
        print(delta, end="", flush=True)
    print(f"\n[streaming] first output at {first:.1f}s, finished at {time.perf_counter() - start:.1f}s")


async def main():
    await without_streaming(ChatService())
    service = ChatService()
    await with_streaming(service)
    print("history:", service.history)       # exactly 2 messages, not one per chunk


asyncio.run(main())
