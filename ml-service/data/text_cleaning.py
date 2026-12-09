# This module provides repeatable text cleaning for all ML models.
import re
import string
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS


def clean_text(text: str) -> str:
    text = str(text or "").lower()
    text = re.sub(r"https?://\S+|www\.\S+", " ", text)
    text = re.sub(r"<[^>]+>", " ", text)
    text = text.translate(str.maketrans("", "", string.punctuation))
    tokens = [token for token in re.findall(r"\b[A-Za-z0-9+#.]+\b", text) if token not in ENGLISH_STOP_WORDS]
    return " ".join(tokens)
