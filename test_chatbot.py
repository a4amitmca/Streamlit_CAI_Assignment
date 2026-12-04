from src.orchestrator import CampusChatbot

bot = CampusChatbot()

print(
    bot.chat(
        "Amit",
        "I like technology"
    )
)

print()

print(
    bot.chat(
        "Amit",
        "recommend events"
    )
)

print()

print(
    bot.chat(
        "Amit",
        "machine learning workshop"
    )
)
