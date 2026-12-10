"""The Postman request from the lecture, using only Python's standard library."""
import json
import os
import urllib.request

base_url = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")

request = urllib.request.Request(
    f"{base_url}/responses",                                       # where
    headers={
        "Authorization": f"Bearer {os.environ['OPENAI_API_KEY']}",  # who
        "Content-Type": "application/json",
    },
    data=json.dumps({
        "model": os.getenv("OPENAI_MODEL", "gpt-5-mini"),           # which
        "input": "Explain Docker in two simple sentences.",         # what
    }).encode(),
)

with urllib.request.urlopen(request) as response:
    data = json.load(response)

# The answer is nested inside "output"
for item in data["output"]:
    if item["type"] == "message":
        for part in item["content"]:
            if part["type"] == "output_text":
                print(part["text"])

print("\nToken usage:", data["usage"])
