import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

# Groq speaks the OpenAI API, so we reuse the openai SDK with Groq's URL.
client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url=os.getenv("LLM_BASE_URL", "https://api.groq.com/openai/v1"),
)
MODEL = os.getenv("LLM_MODEL", "openai/gpt-oss-120b")


def ask_llm(prompt: str) -> str:
    """Send a prompt to the LLM and return its reply as a JSON string."""
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        response_format={"type": "json_object"},  # always get valid JSON back
    )
    return response.choices[0].message.content
