
# Basic Chatbot with Predefined Answers

print("🤖 Welcome to Simple Chatbot!")
print("Type 'bye' to exit.")
print("--------------------------------")

while True:
    user = input("You: ").lower().strip()

    if user in ["hi", "hello", "hey"]:
        print("Bot: Hello! Nice to meet you.")

    elif "your name" in user:
        print("Bot: I am a Simple Chatbot.")

    elif "how are you" in user:
        print("Bot: I am fine. Thank you!")

    elif "help" in user:
        print("Bot: Sure! How can I help you?")

    elif "time" in user:
        print("Bot: Please check your device clock.")

    elif "thank" in user:
        print("Bot: You're welcome!")

    elif user == "bye":
        print("Bot: Goodbye! Have a nice day.")
        break

    else:
        print("Bot: Sorry, I don't understand your question.")
