import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from recommender import recommend

load_dotenv()
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")

SYSTEM_PROMPT = (
    "You are Cairn, a career guidance assistant for university students in technical fields. "
    "Ask about skills and interests before recommending. Be brief and concrete. "
    "If asked about something unrelated to studies or careers, say you cannot help with it."
)


def reply(history):
    """history: list of {"role": "user" | "assistant", "content": str}."""
    user_text = " ".join(m["content"] for m in history if m["role"] == "user")
    matches = recommend(user_text)
    system = SYSTEM_PROMPT
    if matches:
        system += " Careers from our database that may fit: " + "; ".join(
            f"{c['name']} (study: {c['study']})" for c in matches
        )
    contents = [
        types.Content(
            role="user" if m["role"] == "user" else "model",
            parts=[types.Part(text=m["content"])],
        )
        for m in history
    ]
    client = genai.Client()  # reads GEMINI_API_KEY
    response = client.models.generate_content(
        model=MODEL,
        contents=contents,
        config=types.GenerateContentConfig(system_instruction=system),
    )
    return response.text or "Sorry, I could not generate an answer. Try rephrasing."
