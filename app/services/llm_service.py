
import os
import logging
from dotenv import load_dotenv

load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY", "").strip()
if not groq_api_key:
    raise RuntimeError(
        "GROQ_API_KEY is not configured. Add it to .env or your environment before running the application."
    )

try:
    from groq import Groq
except ImportError as exc:
    raise ImportError(
        "The groq package is required. Install project dependencies with: pip install -r requirements.txt"
    ) from exc

MODEL_NAME = "llama-3.3-70b"
client = Groq(api_key=groq_api_key)
logger = logging.getLogger(__name__)

def call_llm(prompt: str):
    logger.debug("Calling Groq LLM with model %s", MODEL_NAME)
    res = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}],
    )
    return res.choices[0].message.content
