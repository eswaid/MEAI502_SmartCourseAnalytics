"""Shared sentence splitter.

Models 1 and 2 (aspect detection, aspect sentiment) and the annotation
notebook must all split reviews into sentences the same way, so the
function lives here once and is imported everywhere it is needed.
"""

import nltk

MIN_WORDS = 3


def split_into_sentences(text):
    """Split review text into sentences, dropping sentences with fewer
    than MIN_WORDS words.

    Returns a list of sentence strings (stripped, non-empty, >= MIN_WORDS words).
    """
    if not isinstance(text, str) or not text.strip():
        return []

    raw_sentences = nltk.sent_tokenize(text)

    sentences = []
    for s in raw_sentences:
        s = s.strip()
        if not s:
            continue
        n_words = len(s.split())
        if n_words < MIN_WORDS:
            continue
        sentences.append(s)

    return sentences
