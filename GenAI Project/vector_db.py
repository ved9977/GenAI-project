try:
    import faiss
except:
    faiss = None

import numpy as np
import os

VECTOR_DB_PATH = "faiss_index.bin"
DIMENSION = 512


def embed_text(text):
    np.random.seed(abs(hash(text)) % (10**6))
    return np.random.rand(DIMENSION).astype("float32")


def create_index():
    if faiss is None:
        return None
    return faiss.IndexFlatL2(DIMENSION)


def load_index():
    if faiss is None:
        return None

    if os.path.exists(VECTOR_DB_PATH):
        return faiss.read_index(VECTOR_DB_PATH)

    return create_index()


def save_index(index):
    if faiss is None or index is None:
        return

    faiss.write_index(index, VECTOR_DB_PATH)


def retrieve_similar_examples(query_text, k=3):
    index = load_index()

    if index is None:
        return []

    if index.ntotal == 0:
        return []

    query_vec = embed_text(query_text)

    D, I = index.search(np.expand_dims(query_vec, axis=0), k)

    return [f"Marketing Example {i}" for i in I[0]]