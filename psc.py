"""Deterministic tile feasibility checks; not a lexical validator."""
from collections import Counter
import unicodedata

ALPHABET = frozenset("aąbcćdeęfghijklłmnńoóprsśtuwyzźż")

def normalize(text: str) -> str:
    return unicodedata.normalize("NFC", text.lower())

def letters(text: str) -> Counter:
    text = normalize(text)
    if not text or any(c not in ALPHABET for c in text):
        raise ValueError("Expected nonempty Polish Scrabble tile sequence")
    return Counter(text)

def tile_feasible(word: str, rack: str) -> bool:
    """Check multiplicities only; no blanks, board or dictionary."""
    available = letters(rack)
    if sum(available.values()) > 7:
        raise ValueError("Rack cannot contain more than seven tiles")
    return not (letters(word) - available)
