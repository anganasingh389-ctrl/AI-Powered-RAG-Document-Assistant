import numpy as np
import faiss
from sentence_transformers import SentenceTransformer


embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

chunks = []
index = None


def split_text(text: str, chunk_size: int = 500, overlap: int = 50):
    words = text.split()

    result = []
    start = 0

    while start < len(words):
        end = start + chunk_size

        chunk = " ".join(words[start:end])

        if chunk.strip():
            result.append(chunk)

        start += chunk_size - overlap

    return result


def create_embeddings(document_chunks):
    embeddings = embedding_model.encode(
        document_chunks,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    return embeddings.astype("float32")


def build_vector_index(document_chunks):
    global chunks
    global index

    chunks = document_chunks

    embeddings = create_embeddings(chunks)

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatIP(dimension)

    index.add(embeddings)

    return len(chunks)

def search_similar_chunks(question: str, top_k: int = 4):
    if index is None or not chunks:
        return []

    question_embedding = embedding_model.encode(
        [question],
        convert_to_numpy=True,
        normalize_embeddings=True
    ).astype("float32")

    scores, indices = index.search(question_embedding, top_k)

    results = []

    for score, idx in zip(scores[0], indices[0]):
        if idx >= 0 and idx < len(chunks):
            results.append({
                "text": chunks[idx],
                "score": float(score)
            })

    return results
