from src.retrieval import EventRetriever

retriever = EventRetriever(
    "data/events.csv"
)

results = retriever.search(
    "machine learning workshop"
)

print(results)
