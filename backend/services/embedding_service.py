"""
Embedding Service
RedhuS AI v2.0

Centralized SentenceTransformer loader.
Loads model only once.
"""


from sentence_transformers import SentenceTransformer
from config import (
    EMBEDDING_MODEL,
    HF_TOKEN
)

import threading


_embedding_model = None

_lock = threading.Lock()


def get_embedding_model():

    global _embedding_model


    if _embedding_model is None:

        with _lock:

            if _embedding_model is None:


                print(
                    "Loading embedding model..."
                )


                _embedding_model = SentenceTransformer(

                    EMBEDDING_MODEL,

                    token=HF_TOKEN

                )


    return _embedding_model