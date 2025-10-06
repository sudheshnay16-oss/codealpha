def chatbot():
    print("Hello! I am a simple chatbot. Type 'exit' to end the chat.")

    responses = {
        "hello": "Hi there! How can I help you?",
        "hi": "Hello! What can I do for you today?",
        "how are you": "I'm just a program, but thanks for asking!",
        "help": "Sure, I can help. What do you need?",
        "bye": "Goodbye! Have a great day!",
        "thank you": "You're welcome!"
    }

    while True:
        user_input = input("You: ").lower()

        if user_input == 'exit':
            print("Chatbot: Goodbye!")
            break

        response = None
        for key in responses:
            if key in user_input:
                response = responses[key]
                break

        if response:
            print(f"Chatbot: {response}")
        else:
            print("Chatbot: Sorry, I don't understand that.")

if __name__ == "__main__":
    chatbot()
