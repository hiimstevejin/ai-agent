import os

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

CHROMA_PATH = "chroma"
# DATA_PATH = "/Users/stevejin/Desktop/all/notes/Obsidian"
DATA_PATH = "/Users/stevejin/Desktop/all/notes/nextDocs"


def load_environment():
    load_dotenv()
    if not os.getenv("OPENAI_API_KEY"):
        raise ValueError("OPENAI_API_KEY environment variable not set")


def get_model():
    """Initializes and returns the chat model."""
    model = init_chat_model(
        "gpt-4.1-mini", temperature=0.5, timeout=10, max_tokens=1000
    )
    return model
