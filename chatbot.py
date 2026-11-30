"""CodeAlpha Task 4: A small rule-based console chatbot."""


def get_reply(message):
    """Return a predefined response based on the user's message."""
    message = message.lower().strip()

    if message in ("hello", "hi", "hey"):
        return "Hi! How can I help you?"
    elif "how are you" in message:
        return "I'm fine, thanks! How are you?"
    elif "your name" in message:
        return "I'm a simple Python chatbot."
    elif "help" in message:
        return "You can say hello, ask how I am, or type bye to exit."
    elif message in ("bye", "exit", "quit"):
        return "Goodbye! Have a great day."
    else:
        return "Sorry, I don't understand that yet. Type 'help' to see what I can do."


def main():
    print("=== BASIC CHATBOT ===")
    print("Chat with me. Type 'bye' to end the conversation.")

    while True:
        user_message = input("You: ")
        response = get_reply(user_message)
        print("Bot:", response)

        if user_message.strip().lower() in ("bye", "exit", "quit"):
            break


if __name__ == "__main__":
    main()
