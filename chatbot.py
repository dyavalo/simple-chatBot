import re  # For pattern matching

def chatbot_response(user_input):
    user_input = user_input.lower()
    
    if re.search(r'\b(hello|hi|hey)\b', user_input):
        return "Hello! How can I assist you today?"
    elif re.search(r'\bweather\b', user_input):
        city = re.search(r'in (\w+)', user_input)
        if city:
            return f"The weather in {city.group(1).capitalize()} is sunny! (Check my Weather Dashboard for real data.)"
        return "What's the city for the weather?"
    elif re.search(r'\b(how are you|what\'s up)\b', user_input):
        return "I'm just a bot, but I'm doing great! How about you?"
    elif re.search(r'\b(bye|goodbye|exit)\b', user_input):
        return "Goodbye! Have a wonderful day."
    else:
        return "Sorry, I didn't catch that. Try asking about weather or saying hello!"

print("Chatbot: Hi! I'm a simple rule-based bot. Type 'exit' to quit.")
while True:
    user_input = input("You: ").strip()
    if user_input.lower() in ['exit', 'bye', 'goodbye']:
        print("Chatbot: Goodbye!")
        break
    response = chatbot_response(user_input)
    print(f"Chatbot: {response}")
