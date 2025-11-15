
# ----- Intent Database -----
INTENTS = {
    "greeting": ["hello", "hi", "hey"],
    "help": ["help", "support", "issue"],
    "bye": ["bye", "goodbye", "see you"],
}

# ----- Reply Templates -----
REPLIES = {
    "greeting": "Hello! How can I help you today?",
    "help": "Sure, tell me what problem you're facing.",
    "bye": "Goodbye! Have a nice day.",
    "fallback": "Sorry, I didn't understand that."
}

# ----- Intent Detection -----
def detect_intent(message):
    message = message.lower()

    for intent, keywords in INTENTS.items():
        for word in keywords:
            if word in message:
                return intent
    return "fallback"

# ----- Auto-Reply Generator -----
def generate_reply(intent):
    return REPLIES.get(intent, REPLIES["fallback"])

# ----- Chat Function -----
def chat_system(user_message):
    intent = detect_intent(user_message)
    reply = generate_reply(intent)
    return reply


# Example (this is how the system works)
if __name__ == "__main__":
    while True:
        msg = input("User: ")
        if msg.lower() == "exit":
            break
        print("Bot:", chat_system(msg))
