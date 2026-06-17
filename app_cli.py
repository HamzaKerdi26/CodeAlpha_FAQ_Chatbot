from chatbot_core import get_response

print("🤖 FAQ Chatbot (CLI) ready! Type 'exit' to quit.\n")

while True:
    user = input("You: ")

    if user.lower() == "exit":
        print("Bot 🤖: Goodbye 👋")
        break

    response = get_response(user)
    print("Bot 🤖:", response)