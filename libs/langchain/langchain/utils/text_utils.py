"""Text normalization utilities."""
import re
import string

def normalize_text(text: str) -> str:
    """Normalize text by stripping whitespace, lowering, and removing punctuation."""
    text = text.strip()
    text = text.lower()
    text = re.sub(f"[{re.escape(string.punctuation)}]", "", text)
    text = re.sub(r"\s+", " ", text)
    return text

def count_tokens(text: str) -> int:
    """Count approximate tokens in text."""
    return len(text.split())
