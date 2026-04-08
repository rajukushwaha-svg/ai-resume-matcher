import re

from nltk.corpus import stopwords
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS


def _load_stopwords():
    try:
        return set(stopwords.words("english"))
    except LookupError:
        return set(ENGLISH_STOP_WORDS)


STOP_WORDS = _load_stopwords()


def clean_text(text):
    if not text:
        return ""

    text = re.sub(r"\W+", " ", text)
    text = text.lower().strip()
    words = text.split()
    words = [word for word in words if word not in STOP_WORDS]
    return " ".join(words)
