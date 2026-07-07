import os
import requests

from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

URL = (
    "https://generativelanguage.googleapis.com/v1beta/"
    f"models/gemini-2.5-flash:generateContent?key={API_KEY}"
)


def generate_answer(question: str, context: str) -> str:
    prompt = f"""
You are an AI assistant for document question answering.

Use ONLY the information provided in the context below.

If the answer cannot be found in the context, reply exactly:

I couldn't find that information in the provided context.

Context:
{context}

Question:
{question}

Answer:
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

    return data["candidates"][0]["content"]["parts"][0]["text"]