import faiss
import numpy as np
from rag.embeddings import embed_text

index = faiss.IndexFlatL2(384)
documents = []

def save_chunks(chunks):
    global documents

    vectors = embed_text(chunks)
    index.add(np.array(vectors).astype('float32'))
    documents.extend(chunks)

def search(query, top_k=5):
    vector = embed_text([query])

    D, I = index.search(np.array(vector).astype('float32'), top_k)

    results = []

    for idx in I[0]:
        results.append(documents[idx])

    return results