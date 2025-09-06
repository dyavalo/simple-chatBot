# Simple Chatbot

A rule-based chatbot built in Python that responds to basic user queries like greetings, weather questions, and farewells. This project introduces conditional logic, string matching with regex, and interactive loops—perfect for showcasing beginner AI/NLP concepts in a portfolio.

## Features
- Responds to greetings (e.g., "hello", "hi").
- Handles simple queries like "how are you" or weather (with basic parsing for cities).
- Supports exit commands (e.g., "bye", "exit").
- Uses regex for flexible intent matching.
- Continuous conversation loop until exit.

## Tech Stack
- Python 3.x (built-in libraries: re for regex).

## Installation
1. Clone the repository: git clone https://github.com/yourusername/simple-chatbot.git
2. Navigate to the project directory: cd simple-chatbot
3. No additional dependencies required.

## Usage
1. Run the script: python chatbot.py
2. Interact by typing messages (e.g., "Hi", "What's the weather in Paris?").
3. Type "exit" or "bye" to end.
4. Example interaction:
Chatbot: Hi! I'm a simple rule-based bot. Type 'exit' to quit.
You: Hello
Chatbot: Hello! How can I assist you today?
You: Weather in New York
Chatbot: The weather in New York is sunny! (Check my Weather Dashboard for real data.)
You: Bye
Chatbot: Goodbye!
