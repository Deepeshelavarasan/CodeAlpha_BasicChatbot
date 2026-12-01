import random
from datetime import datetime

def chatbot():

    print("=" * 40)
    print("         PYTHON CHATBOT")
    print("=" * 40)

    print("Bot: Hello! Welcome to my chatbot.")
    print("Bot: You can ask me different questions.")
    print("Bot: Type 'help' to see available commands.")
    print("Bot: Type 'bye' to exit.")
    print("-" * 40)

    while True:

        user = input("You: ").lower().strip()

        # Greetings
        if user in ["hello", "hi", "hey", "hii", "hiii"]:
            print("Bot: Hello! Nice to meet you!")

        elif "good morning" in user:
            print("Bot: Good morning! Have a wonderful day!")

        elif "good evening" in user:
            print("Bot: Good evening! How can I help you?")

        # Personal questions
        elif "how are you" in user:
            print("Bot: I'm doing great! Thanks for asking.")

        elif "your name" in user:
            print("Bot: My name is Python Chatbot.")

        elif "who created you" in user:
            print("Bot: I was created using Python programming.")

        elif "your age" in user:
            print("Bot: I'm just a program, so I don't have an age!")

        # General questions
        elif "what can you do" in user:
            print("Bot: I can chat, tell jokes, and answer simple questions.")

        elif "time" in user:
            current_time = datetime.now().strftime("%I:%M %p")
            print("Bot: Current time is", current_time)

        elif "date" in user or "today" in user:
            current_date = datetime.now().strftime("%d-%m-%Y")
            print("Bot: Today's date is", current_date)

        # Jokes
        elif "joke" in user:
            jokes = [
                "Why did the computer get cold? Because it left its Windows open!",
                "Why do programmers love Python? Because it's easy to understand!",
                "Why was the computer tired? It had too many tabs open!"
            ]

            print("Bot:", random.choice(jokes))

        # Education
        elif "study" in user or "exam" in user:
            print("Bot: Work hard, stay focused, and believe in yourself!")

        elif "python" in user:
            print("Bot: Python is a popular programming language.")

        # Conversation
        elif "thank" in user:
            print("Bot: You're welcome! Happy to help.")

        elif "love you" in user:
            print("Bot: That's very kind of you!")

        elif "good night" in user:
            print("Bot: Good night! Sweet dreams.")

        # Help command
        elif user == "help":
            print("""
Bot: Here are the things you can ask me:

1. Hello / Hi
2. How are you?
3. What is your name?
4. Who created you?
5. What can you do?
6. What is the time?
7. What is today's date?
8. Tell me a joke
9. Give me study motivation
10. What is Python?
11. Thank you
12. Good night
13. Bye
""")

        # Exit
        elif user in ["bye", "exit", "quit"]:
            print("Bot: Goodbye! It was nice chatting with you.")
            break

        # Empty input
        elif user == "":
            print("Bot: Please type something.")

        # Unknown input
        else:
            print("Bot: Sorry, I don't understand that.")
            print("Bot: Type 'help' to see what you can ask.")

    print("-" * 40)
    print("Chat session ended successfully!")
    print("=" * 40)


# Start chatbot
if __name__ == "__main__":
    chatbot()