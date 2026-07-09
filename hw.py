import random

print("=" * 40)
print("🤖 Welcome to Smart Rule-Based Chatbot")
print("Type 'bye' to exit.")
print("=" * 40)

while True:
    user = input("\nYou: ").lower()

    if user in ["hi", "hello", "hey"]:
        print("Bot:", random.choice([
            "Hello! 👋",
            "Hi there!",
            "Hey! How can I help you?"
        ]))

    elif "how are you" in user:
        print("Bot: I'm doing great! Thanks for asking.")

    elif "your name" in user:
        print("Bot: My name is SmartBot.")

    elif "time" in user:
        from datetime import datetime
        print("Bot: Current time is", datetime.now().strftime("%I:%M %p"))

    elif "date" in user:
        from datetime import datetime
        print("Bot: Today's date is", datetime.now().strftime("%d-%m-%Y"))

    elif "weather" in user:
        print("Bot: Sorry, I can't check live weather, but I hope it's a nice day!")

    elif "python" in user:
        print("Bot: Python is a powerful programming language used for AI, web development, and more.")

    elif "help" in user:
        print("Bot: You can ask me about:")
        print("- Time")
        print("- Date")
        print("- Python")
        print("- My name")
        print("- How are you")

    elif user in ["thanks", "thank you"]:
        print("Bot: You're welcome! 😊")

    elif user == "bye":
        print("Bot: Goodbye! Have a great day! 👋")
        break

    else:
        print("Bot: Sorry, I don't understand that. Type 'help' to see what I can do.")