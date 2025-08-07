import random

responses = {
    "greeting": ["Hello!", "Hi there!", "Greetings!", "Howdy!", "Hey!", "What's up?", "Good to see you!"],
    "how_are_you": ["I'm doing great! Thanks for asking.", "I'm just a bot, but I'm feeling awesome!", "All good here. How about you?"],
    "farewell": ["Goodbye!", "See you later!", "Take care!", "Bye!", "Catch you later!"],
    "thanks": ["You're welcome!", "No problem!", "Anytime!", "My pleasure!", "Glad to help!"],
    "help": ["How can I assist you?", "I'm here to help!", "What do you need help with?"],
    "contact": ["You can reach us at contact@example.com", "Email us at support@example.com", "Call us at 9347504124 or 8529674123"],
    "bot_info": ["I'm your friendly chatbot! I can chat, answer questions, and help you out.", "I'm just a simple chatbot built with Python!", "I’m here to assist you anytime!"],
    "joke": ["Why don't scientists trust atoms? Because they make up everything!", 
             "I told my computer I needed a break, and it said 'No problem, I’ll go to sleep.'",
             "Why was the math book sad? Because it had too many problems."],
    "default": ["I'm not sure how to respond to that.", "Could you rephrase?", "Hmm, I didn’t get that. Try asking differently."]
}

def get_response(intent):
    return random.choice(responses.get(intent, responses["default"]))

def chatbot_response(user_input):
    user_input = user_input.lower()

    # Keyword matching for different intents
    if any(word in user_input for word in ["hi", "hello", "hey"]):
        return get_response("greeting")
    elif "how are you" in user_input:
        return get_response("how_are_you")
    elif any(word in user_input for word in ["bye", "goodbye", "see you"]):
        return get_response("farewell")
    elif "thank" in user_input:
        return get_response("thanks")
    elif "help" in user_input:
        return get_response("help")
    elif "contact" in user_input or "email" in user_input or "phone" in user_input:
        return get_response("contact")
    elif "who are you" in user_input or "what can you do" in user_input:
        return get_response("bot_info")
    elif "joke" in user_input or "funny" in user_input:
        return get_response("joke")
    
    # Default fallback
    return get_response("default")

# Main chatbot loop
if __name__ == "__main__":
    print("🤖 Chatbot is running... Type your message! (Type 'exit' to quit)\n")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit", "bye"]:
            print("Chatbot: Goodbye!")
            break
        print("Chatbot:", chatbot_response(user_input))
