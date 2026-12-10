"""The same call using the OpenAI library: a support ticket summarizer."""
import os

from openai import OpenAI

MODEL = os.getenv("OPENAI_MODEL", "gpt-5-mini")


def summarize(ticket: str) -> str:
    client = OpenAI()  # reads OPENAI_API_KEY
    response = client.responses.create(
        model=MODEL,
        input=f"Summarize this support ticket in 2 lines:\n\n{ticket}",
    )
    print(f"[tokens in: {response.usage.input_tokens}, out: {response.usage.output_tokens}]")
    return response.output_text


if __name__ == "__main__":
    print(summarize(
        "Our production deployment has failed three times since yesterday. "
        "The payment-service container keeps restarting and customers are "
        "getting 502 errors. Can someone investigate urgently?"
    ))
