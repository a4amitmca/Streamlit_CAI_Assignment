import pandas as pd
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer


class EventRetriever:
    def __init__(self, csv_path):
        self.df = pd.read_csv(csv_path)

        self.model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

        self.texts = (
            self.df["title"] + " "
            + self.df["description"]
        ).tolist()

        self.embeddings = self.model.encode(
            self.texts,
            convert_to_numpy=True
        )

        dimension = self.embeddings.shape[1]

        self.index = faiss.IndexFlatL2(
            dimension
        )

        self.index.add(
            self.embeddings.astype(
                np.float32
            )
        )

    def search(
        self,
        query,
        top_k=3
    ):
        query_embedding = self.model.encode(
            [query],
            convert_to_numpy=True
        )

        distances, indices = self.index.search(
            query_embedding.astype(np.float32),
            top_k
        )

        results = self.df.iloc[
            indices[0]
        ]

        return results[
            [
                "title",
                "category",
                "date",
                "venue"
            ]
        ]
