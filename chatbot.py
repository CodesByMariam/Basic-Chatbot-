def chatbot():
    print("🤖 Bot: Assalam o Alaikum! I am your Chatbot")
    print("🤖 Bot: Type 'bye' to exit\n")

    while True:
        user = input("You: ").lower()

        if user == "hello" or user == "hi" or user == "salam":
            print("Bot: Walaikum Salam! How are you, Mariam? 😊")

        elif user == "how are you" or user == "kesi ho":
            print("Bot: I am doing great! How about you?")

        elif "name" in user:
            print("Bot: My name is AI Bot. Your name is Mariam, right?")

        elif "help" in user:
            print("Bot: I understand 'hello', 'how are you', 'name', 'bye'")

        elif user == "bye" or user == "khuda hafiz":
            print("Bot: Allah Hafiz Mariam! See you again ❤️")
            break

        else:
            print("Bot: Sorry, I didn't understand that. Try typing 'help'")

chatbot()
