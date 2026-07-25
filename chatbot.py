print("🤖 Welcome to My Chatbot")
print("Type 'bye' to exit.\n")

while True:
    user = input("You: ")

    if user.lower() == "hello":
        print("Bot: Hi! How are you?")
    elif user.lower() == "how are you":
        print("Bot: I am fine. Thank you!")
    elif user.lower() == "what is your name":
        print("Bot: My name is CodeAlpha Bot.")
    elif user.lower() == "bye":
        print("Bot: Goodbye! Have a nice day.")
        break
    else:
        print("Bot: Sorry, I don't understand.")