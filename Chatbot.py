# ============================================
#   TASK 2: Basic Rule-Based Chatbot in Python
# ============================================

def get_response(user_input):
    """Return a predefined reply based on user input."""
    user_input = user_input.lower().strip()


    if user_input in ["hello", "hi", "hey", "assalam o alaikum"]:
        return "Hi there! 👋 How can I help you?"

    elif user_input in ["how are you", "how are you?", "how r you", "how are u","how do you do"]:
        return "I'm fine, thanks for asking! 😊 What about you?"

    elif user_input in ["i am fine", "i'm fine", "good", "i am good", "doing well"]:
        return "Great to hear that! 🎉"

    elif user_input in ["what is your name", "what's your name", "who are you"]:
        return "I'm ChatBot 🤖, your simple Python assistant!"

    elif user_input in ["what can you do", "help", "help me"]:
        return "I can chat with you! Try saying hello, asking how I am, or saying bye."

    elif user_input in ["bye", "goodbye", "see you", "exit", "quit"]:
        return "Goodbye! 👋 Have a great day!"

    else:
        return "Sorry, I didn't understand that. 🤔 Try: hello / how are you / bye"


def chat():
    """Main loop to run the chatbot."""
    print("=" * 40)
    print("   Welcome to ChatBot! 🤖")
    print("   Type 'bye' or 'quit' to exit.")
    print("=" * 40)

    while True:
        user_input = input("\nYou: ")

        if user_input.strip() == "":
            print("ChatBot: Please type something!")
            continue

        response = get_response(user_input)
        print(f"ChatBot: {response}")

        # Exit the loop if user says bye
        if user_input.lower().strip() in ["bye", "goodbye", "see you", "exit", "quit"]:
            break


# Entry point
if __name__ == "__main__":
    chat()