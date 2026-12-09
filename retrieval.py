import csv
from pathlib import Path
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

DATA_PATH = Path(__file__).parent / "data" / "events.csv"
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

class EventRetriever:
    """MiniLM sentence embeddings indexed and searched with FAISS."""
    def __init__(self, data_path=DATA_PATH, model_name=MODEL_NAME):
        with open(data_path, newline="", encoding="utf-8") as f:
            self.events = list(csv.DictReader(f))
        if not self.events:
            raise ValueError("The event dataset is empty.")
        self.model = SentenceTransformer(model_name)
        self.documents = [
            f"{e['title']}. Category: {e['category']}. {e['description']} "
            f"Date: {e['event_date']}. Venue: {e['venue']}."
            for e in self.events
        ]
        vectors = self.model.encode(
            self.documents, convert_to_numpy=True, normalize_embeddings=True,
            show_progress_bar=False
        ).astype("float32")
        # Event and query vectors are unit-normalized, so their inner product
        # equals cosine similarity.
        self.index = faiss.IndexFlatIP(vectors.shape[1])
        self.index.add(vectors)
        self.vectors = vectors

    def search(self, query, k=5, category=None, min_similarity=0.40):
        """Rank up to k event candidates and return those that pass the filters.

        The similarity cutoff and optional category filter can reduce the
        number of results returned.
        """
        if not query or not query.strip():
            return []

        qv = self.model.encode(
            [query],
            convert_to_numpy=True,
            normalize_embeddings=True,
            show_progress_bar=False
        ).astype("float32")

        scores, indices = self.index.search(
            qv, min(max(k, 1), len(self.events))
        )

        results = []

        for score, idx in zip(scores[0], indices[0]):
            if idx < 0:
                continue

            # Reject weak semantic matches
            if float(score) < min_similarity:
                continue
            # FAISS returns a vector position, which matches the event's CSV row order.
            event = self.events[int(idx)].copy()

            if category and event["category"] != category:
                continue

            event["similarity"] = float(score)
            results.append(event)

        return results

    def categories(self):
        return sorted({e["category"] for e in self.events})
