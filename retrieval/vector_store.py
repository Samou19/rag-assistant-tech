import faiss
import numpy as np

class VectorStore:
    def __init__(self, dim):
        self.index = faiss.IndexFlatIP(dim)
        self.texts = []
        self.meta = []

    def add(self, embeddings, texts, meta):
        self.index.add(np.array(embeddings))
        self.texts.extend(texts)
        self.meta.extend(meta)

    def search(self, query_emb, top_k=5):
        scores, idxs = self.index.search(
            np.array([query_emb]), top_k
        )
        results = []
        for i, score in zip(idxs[0], scores[0]):
            results.append({
                "text": self.texts[i],
                "source": self.meta[i],
                "score": float(score)
            })
        return results
