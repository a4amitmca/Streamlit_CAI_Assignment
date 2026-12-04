from src.memory import MemoryManager

memory = MemoryManager()

memory.save_preference(
    "Amit",
    "Technology"
)

memory.save_preference(
    "Amit",
    "AI"
)

print(
    memory.get_preferences(
        "Amit"
    )
)
