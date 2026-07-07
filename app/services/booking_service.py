import json
import os
import requests

from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

URL = (
    "https://generativelanguage.googleapis.com/v1beta/"
    f"models/gemini-2.5-flash:generateContent?key={API_KEY}"
)


def extract_booking_details(message: str):
    prompt = f"""
Extract the interview booking details from the message.

Return ONLY valid JSON.

Format:

{{
    "name": "...",
    "email": "...",
    "date": "...",
    "time": "..."
}}

Message:

{message}
"""

    body = {
        "contents": [
            {
                "parts": [
                    {
                        "text": prompt
                    }
                ]
            }
        ]
    }

    response = requests.post(URL, json=body)

    response.raise_for_status()

    data = response.json()

    text = data["candidates"][0]["content"]["parts"][0]["text"]

    # Remove markdown if Gemini wraps JSON in ```json
    text = text.replace("```json", "").replace("```", "").strip()

    return json.loads(text)