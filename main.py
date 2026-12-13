
import random
from datetime import datetime
import json
import os
from google import genai

# Store the user's name
user_name = ""
memory = {}
history = []
# Predefined chatbot responses
jokes = [
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "Why did the computer go to the doctor? It had a virus!",
    "There are 10 types of people: those who understand binary and those who don't."
]


def greet():
    print("=" * 40)
    print("        WELCOME TO PYBUDDY")
    print("=" * 40)
    print("Hello! I am PyBuddy, your personal chatbot.")
    print("Type 'help' to see what I can do.")
    print("Type 'bye' to exit.")
    print("=" * 40)



def respond(message):
    global user_name

    message = message.lower().strip()
    words = message.split()
    message = message.replace("who is my favorite", "what is my favorite")

    if message.startswith("my name is "):
        user_name = message[11:].strip().title()

        if user_name:
            return f"Nice to meet you, {user_name}!"

        return "Please tell me your name."

    elif any(w in words for w in ["hello", "hi", "hey", "howdy"]):
        greetings = [
            "Hey there!",
            "Hello! Nice to see you!",
            "What's up?",
            "Hey! How are you doing?"
        ]

        if user_name:
            return random.choice(greetings) + f" {user_name}!"

        return random.choice(greetings)

    elif "your name" in message:
        return "My name is PyBuddy!"

    elif any(phrase in message for phrase in ["how are you", "how are you doing", "how's it going"]):
        responses = [
            "I'm feeling fantastic!",
            "Couldn't be better!",
            "I'm having a great day!",
            "Just chilling in the computer!"
        ]
        return random.choice(responses)

    elif "thank you" in message:
        return "You're very welcome!"

    elif "who created you" in message:
        return "I was created by my developer!"

    elif "your purpose" in message:
        return "My purpose is to make your day a little easier!"

    elif "do you like humans" in message:
        return "Humans are very fascinating!!"

    elif "are you intelligent" in message:
        return "I'm still learning, but I'm getting smarter!"

    elif any(e in words for e in ["joke"]):
        return random.choice(jokes)

    elif "time" in message:
        now = datetime.now()
        return "The current time is " + now.strftime("%H:%M:%S")

    elif "date" in message:
        today = datetime.now()
        return "Today's date is " + today.strftime("%d/%m/%Y")

    elif "help" in message:
        return """
I can currently:
1. Greet you
2. Remember your name
3. Tell jokes
4. Tell you the time
5. Tell you the date
6. Have a basic conversation

Type 'bye' to exit.
"""

    elif message in ["bye", "exit", "quit"]:
        return "Goodbye! It was nice chatting with you."

    elif message.startswith("remember that "):
     fact = message[14:]
     memory["fact"] = fact
     return "Got it! I'll remember that."

    elif "what do you remember" in message:
     if "fact" in memory:
        return "You told me: " + memory["fact"]
     return "You haven't told me anything to remember yet!"

    elif message.startswith("my favorite"):
     parts = message.split(" is ", 1)
     thing = parts[0].replace("my favorite ", "")
     value = parts[1]
     memory[thing] = value
     return f"Cool! Your favorite {thing} is {value}."

    elif message.startswith( "what is my favorite"):
     thing = message.replace("what is my favorite", "").replace("?","").strip()
     if thing in memory:
         return f"Your favorite {thing} is {memory[thing]}."
     return f"You never told me your favorite {thing}!"

    else:
        return ask_ai(message)

def save_memory():
    with open("memory.json", "w") as file:
        json.dump(memory, file)   

def ask_ai(message):
    try:
        # Build a fact card from everything PyBuddy knows
        facts = []

        if user_name:
            facts.append(f"The user's name is {user_name}.")

        for thing, value in memory.items():
            if thing == "fact":
                facts.append(f"The user told you to remember this: {value}.")
            else:
                facts.append(f"The user's favorite {thing} is {value}.")

        context = "\n".join(facts)

        api_key = os.environ.get("GEMINI_API_KEY")

        if not api_key:
            return "My AI key isn't set up. Ask my developer!"

        # Build the conversation script FIRST
        contents = []

        for user_msg, bot_msg in history[-6:]:
            contents.append({"role": "user", "parts": [{"text": user_msg}]})
            contents.append({"role": "model", "parts": [{"text": bot_msg}]})

        contents.append({"role": "user", "parts": [{"text": message}]})

        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=contents,
            config=genai.types.GenerateContentConfig(
                system_instruction=(
                    "You are PyBuddy, a friendly and enthusiastic personal "
                    "chatbot. Keep answers short and fun, like a chat message. "
                    "Here is what you know about the user:\n" + context
                )
            )
        )
        return response.text
    except Exception as e:
        return f"DEBUG ERROR: {e}"

def main():
    global memory
    try:
        with open("memory.json", "r") as file:
            memory = json.load(file)
    except FileNotFoundError:
        pass
    greet()

    while True:
        user_input = input("\nYou: ")
        if not user_input.strip():
         print("PyBuddy: Please type something!")
         continue
        response = respond(user_input)

        print("PyBuddy:", response)
        history.append((user_input, response))

        if user_input.lower().strip() in ["bye", "exit", "quit"]:
            save_memory()
            break


# Start the chatbot
if __name__ == "__main__":
    main()
