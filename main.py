from text_to_speech import speak
from speech_to_text import take_command
from datetime import datetime
import pywhatkit
import wolframalpha
import os
import requests
import re

# Initialize WolframAlpha client
app_id = "L6JWAH-TXV943EQRP"
client = wolframalpha.Client(app_id)

# Wikipedia summary using REST API
def get_wikipedia_summary(topic):
    search_url = "https://en.wikipedia.org/w/api.php"
    search_params = {
        "action": "query",
        "list": "search",
        "srsearch": topic,
        "format": "json"
    }
    search_response = requests.get(search_url, params=search_params)
    search_data = search_response.json()

    if search_data.get("query", {}).get("search"):
        best_match = search_data["query"]["search"][0]["title"]
        summary_url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{best_match.replace(' ', '_')}"
        summary_response = requests.get(summary_url)
        if summary_response.status_code == 200:
            data = summary_response.json()
            if "extract" in data:
                return data["extract"]
    return "Sorry, I couldn't find anything about that topic."

# Number words mapping
words_to_numbers = {
    "zero": "0", "one": "1", "two": "2", "three": "3", "four": "4",
    "five": "5", "six": "6", "seven": "7", "eight": "8", "nine": "9",
    "ten": "10", "eleven": "11", "twelve": "12", "thirteen": "13",
    "fourteen": "14", "fifteen": "15", "sixteen": "16", "seventeen": "17",
    "eighteen": "18", "nineteen": "19", "twenty": "20"
}

def words_to_digits(text):
    for word, digit in words_to_numbers.items():
        text = re.sub(rf"\b{word}\b", digit, text)
    return text

def run_assistant():
    speak("Hello, how can I assist you today?")

    while True:
        query = take_command()
        if not query:
            continue
        query = query.lower().strip()
        print("You said:", query)

        if "hello" in query or "hi" in query:
            speak("Hi there! How can I help you?")

        elif any(phrase in query for phrase in ["your name", "what is your name", "ur name", "name please"]) or \
             ("name" in query and ("your" in query or "what" in query)):
            speak("My name is Mini developed by Sridhar Sanapala, a CSE Student at Satya Institute of Technology and Management.")

        elif any(phrase in query for phrase in ["who are you", "who r u", "hu r u"]) or \
             ("who" in query and "you" in query):
            speak("I am Mini, a Voice Assistant developed using Python Programming Language by Sridhar Sanapala, a CSE student at Satya Institute of Technology and Management.")

        elif "time" in query:
            current_time = datetime.now().strftime('%I:%M %p')
            speak(f"The time is {current_time}")

        elif "date" in query:
            today = datetime.now().strftime('%A, %B %d, %Y')
            speak(f"Today is {today}")

        elif "search" in query:
            search_query = query.replace("search", "").strip()
            if search_query:
                speak(f"Searching for {search_query}")
                pywhatkit.search(search_query)
            else:
                speak("Please specify something to search for.")

        elif "wikipedia" in query:
            topic = query.replace("wikipedia", "").strip()
            if topic:
                speak(f"Searching Wikipedia for {topic}")
                summary = get_wikipedia_summary(topic)
                speak(summary)
            else:
                speak("Please say a topic to search on Wikipedia.")

        elif "remind me to" in query:
            task = query.replace("remind me to", "").strip()
            if task:
                with open("reminders.txt", "a") as file:
                    file.write(task + "\n")
                speak(f"I've added '{task}' to your reminders.")
            else:
                speak("Please say what you want me to remind you.")

        elif "show reminders" in query or "my reminders" in query or "show my reminders" in query:
            if os.path.exists("reminders.txt"):
                with open("reminders.txt", "r") as file:
                    reminders = file.readlines()
                if reminders:
                    speak("Here are your reminders:")
                    for r in reminders:
                        speak(r.strip())
                else:
                    speak("You have no reminders.")
            else:
                speak("You have no reminders.")

        elif "play" in query:
            song_query = query.replace("play", "").replace("song", "").replace("on youtube", "").replace("video", "").strip()
            if song_query:
                speak(f"Playing {song_query} on YouTube")
                pywhatkit.playonyt(song_query)
            else:
                speak("Please tell me what you want me to play.")

        elif "calculate" in query or "what is" in query or "question" in query:
            # Remove trigger words and get the expression directly from query
            question = query.lower().replace("calculate", "").replace("what is", "").replace("question", "").strip()

            if not question:  # If no expression given, then ask
                speak("What would you like me to calculate?")
                question = take_command()

            if question:
                try:
                    # First, try WolframAlpha
                    result = client.query(question)
                    answer = next(result.results).text
                    speak(answer)
                except Exception:
                    try:
                        # Replace spoken math words with symbols
                        expr = question.lower()\
                                    .replace("plus", "+")\
                                    .replace("minus", "-")\
                                    .replace("times", "*")\
                                    .replace("multiply", "*")\
                                    .replace("multiplied by", "*")\
                                    .replace("divide", "/")\
                                    .replace("divided by", "/")\
                                    .replace("mod", "%")\
                                    .replace("modulus", "%")\
                                    .replace("power", "**")\
                                    .replace("to the power of", "**")

                        result = eval(expr)
                        speak(f"The answer is {result}")
                    except:
                        speak("Sorry, I couldn't calculate that.")


        elif "exit" in query or "stop" in query or "bye" in query:
            speak("Goodbye!")
            break

        else:
            speak("Sorry, I didn't understand that. Try again.")

if __name__ == "__main__":
    run_assistant()
