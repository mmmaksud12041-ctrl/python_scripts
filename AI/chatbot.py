##Create a simple chatbot using predefined rules
# Loop continuously to respond to user messages using fixed rule matching
print("Simple Chatbot (Type 'bye' to exit)")
while True:
    user_input = input("You: ").lower()
    if user_input == "hello" or user_input == "hi":
        print("Bot: Hello! How can I help you today?")
    elif user_input == "how are you?":
        print("Bot: I am just a program, but I am doing great!")
    elif user_input == "your name":
        print("Bot: Iam a simple rule based chatbot")
    elif user_input == "bye":
        print("Bot: Goodbye! Have a nie day.")
        break
    else:
        print("Bot: Sorry, I did not understand that")
