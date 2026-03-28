"""String cleaning helpers."""
import re
import string

def clean_text(text: str) -> str:
    """Clean text by stripping, lowercasing, and removing punctuation."""
    text = text.strip()
    text = text.lower()
    text = re.sub(f"[{re.escape(string.punctuation)}]", "", text)
    text = re.sub(r"\s+", " ", text)
    return text

def token_count(text: str) -> int:
    """Count tokens in a string."""
    return len(text.split())
