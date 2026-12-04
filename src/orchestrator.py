from src.retrieval import EventRetriever
from src.memory import MemoryManager


class CampusChatbot:

    def __init__(self):
        self.retriever = EventRetriever(
            "data/events.csv"
        )

        self.memory = MemoryManager()

    def chat(
        self,
        user_name,
        message
    ):
        message = message.lower()

        if "i like" in message:

            interest = (
                message
                .replace("i like", "")
                .strip()
            )

            self.memory.save_preference(
                user_name,
                interest
            )

            return (
                f"Saved preference: "
                f"{interest}"
            )

        if (
            "recommend" in message
            or "suggest" in message
        ):

            prefs = (
                self.memory
                .get_preferences(
                    user_name
                )
            )

            if len(prefs) == 0:
                return (
                    "No preferences saved."
                )

            query = " ".join(prefs)

            results = (
                self.retriever.search(
                    query
                )
            )

            return results.to_string(
                index=False
            )

        results = (
            self.retriever.search(
                message
            )
        )

        return results
