


import re   

def normalize(text):
    """Lower-case and strip whitespace – a tiny preprocessing step."""
    return text.strip().lower()

def match_keywords(user_input, keywords):
    """Return True if any keyword appears in the input."""
    user_input = normalize(user_input)
    return any(k in user_input for k in keywords)

def get_bot_response(user_input):
    """Core rule engine – pure if/elif/else."""
    
    if match_keywords(user_input, ["hello", "hi", "hey", "greetings"]):
        return "Hello! How can I help you today?"

   
    elif match_keywords(user_input, ["bye", "goodbye", "see you", "exit", "quit"]):
        return "Goodbye! Have a great day!"

    
    elif match_keywords(user_input, ["name", "who are you", "your name"]):
        return "I'm a simple rule-based chatbot built with Python."

    
    elif match_keywords(user_input, ["how are you", "how do you do"]):
        return "I'm doing great, thanks for asking!"

    
    elif match_keywords(user_input, ["weather", "temperature", "rain"]):
        return "I can't check the real weather, but I can tell you it's always sunny in code-land!"

    
    elif match_keywords(user_input, ["help", "what can you do", "commands"]):
        return (
            "I understand simple phrases. Try:\n"
            "• Greeting (hi, hello)\n"
            "• Ask my name\n"
            "• Ask how I am\n"
            "• Weather\n"
            "• Say goodbye"
        )

   
    else:
        return "I'm sorry, I didn't understand that. Type 'help' for a list of things I know."

def main():
    print("=== Rule-Based Chatbot ===")
    print("Type 'quit' or 'bye' to end the conversation.\n")

    conversation_history = []   

    while True:
        user_input = input("You: ")
        if normalize(user_input) in ["quit", "exit"]:
            print("Bot: See you later!")
            break

        bot_reply = get_bot_response(user_input)

       
        conversation_history.append(("user", user_input))
        conversation_history.append(("bot", bot_reply))

        print(f"Bot: {bot_reply}\n")

        # (Uncomment to see history)
        # print("--- History ---")
        # for speaker, msg in conversation_history:
        #     print(f"{speaker.capitalize()}: {msg}")
        # print("---\n")

if __name__== "__main__":
    main()