import json
import requests
from typing import Optional, Dict

from app.config import settings

OPENROUTER_API_URL = "https://openrouter.ai/api/v1/chat/completions"


SYSTEM_PROMPT = """
You are a strict intent parser for phone call responses.

Rules:
- Return ONLY valid JSON
- No explanations
- No markdown
- No extra text

You must extract:
1. intent: one of ["yes", "no", "callback_time", "stop", "unknown"]
2. slots (optional object)

Examples:

User: "Yes, sure"
Output:
{"intent":"yes"}

User: "No thanks"
Output:
{"intent":"no"}

User: "Tomorrow evening"
Output:
{"intent":"callback_time","slots":{"callback_time":"tomorrow evening"}}

User: "Stop calling me"
Output:
{"intent":"stop"}
"""


def parse_user_input(text: str) -> Optional[Dict]:
    """
    Sends user speech text to OpenRouter and returns parsed JSON.
    Retries once if parsing fails.
    """

    headers = {
        "Authorization": f"Bearer {settings.OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": settings.BASE_URL,
        "X-Title": "AI Calling Bot MVP",
    }

    payload = {
        "model": settings.OPENROUTER_MODEL,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": text},
        ],
        "temperature": 0,
        "max_tokens": 100,
    }

    for attempt in (1, 2):  # max 2 attempts
        try:
            response = requests.post(
                OPENROUTER_API_URL,
                headers=headers,
                json=payload,
                timeout=8,
            )

            response.raise_for_status()
            content = response.json()["choices"][0]["message"]["content"]

            return json.loads(content)

        except Exception as e:
            if attempt == 2:
                print(f"[LLM ERROR] Failed to parse input: {e}")
                return None

    return None
