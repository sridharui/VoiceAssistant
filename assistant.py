from text_to_speech import speak
from speech_to_text import take_command
from datetime import datetime
import wikipedia
import pywhatkit
import wolframalpha
import os

# Initialize WolframAlpha client
app_id = "L6JWAH-TXV943EQRP"
client = wolframalpha.Client(app_id)

def run_assistant():
    speak("Hello, how can I assist you today?")
    
    while True:
        query = take_command()
        if not query:
            continue

        query = query.lower().strip()
        print("DEBUG - Query received:", query)

        # Greeting
        if any(word in query for word in ["hello", "hi", "hey"]):
            speak("Hi there! How can I help you?")

        # Who are you
        elif any(phrase in query for phrase in ["who are you", "who r u", "hu r u"]) or ("who" in query and "you" in query):
            speak("I am Mini, a voice assistant developed by Sridhar Sanapala, a CSE student at Satya Institute of Technology and Management.")

        # Your name
        elif any(phrase in query for phrase in ["your name", "what is your name", "ur name", "name please"]) or ("name" in query and ("your" in query or "what" in query)):
            speak("My name is Mini, developed by Sridhar Sanapala, a CSE student at Satya Institute of Technology and Management.")

        # Time
        elif "time" in query:
            current_time = datetime.now().strftime('%I:%M %p')
            speak(f"The time is {current_time}")

        # Date
        elif "date" in query:
            today = datetime.now().strftime('%A, %B %d, %Y')
            speak(f"Today is {today}")

        # Wikipedia
        elif "wikipedia" in query:
            topic = query.replace("wikipedia", "").strip()
            if topic:
                speak(f"Searching Wikipedia for {topic}")
                try:
                    summary = wikipedia.summary(topic, sentences=2)
                    speak(summary)
                except wikipedia.exceptions.DisambiguationError as e:
                    speak("Your topic is too broad. Try one of these:")
                    for option in e.options[:3]:
                        speak(option)
                except wikipedia.exceptions.PageError:
                    speak("Sorry, that page does not exist.")
                except Exception:
                    speak("Sorry, I couldn’t find anything on Wikipedia.")
            else:
                speak("Please say a topic to search on Wikipedia.")

        # Song on YouTube
        elif "song" in query or "play song" in query or "play music" in query or "on youtube" in query:
            song = query.replace("play", "").replace("song", "").replace("on youtube", "").strip()
            if not song:
                speak("Which song should I play on YouTube?")
                song = take_command()
            if song:
                speak(f"Playing {song} on YouTube...")
                pywhatkit.playonyt(song)
            else:
                speak("Sorry, I didn't catch the song name.")

        # Search
        elif "search" in query:
            search_query = query.replace("search", "").strip()
            if search_query:
                speak(f"Searching for {search_query}")
                pywhatkit.search(search_query)
            else:
                speak("Please specify something to search for.")

        # Reminder
        elif "remind me to" in query:
            task = query.replace("remind me to", "").strip()
            if task:
                with open("reminders.txt", "a") as file:
                    file.write(task + "\n")
                speak(f"I've added '{task}' to your reminders.")
            else:
                speak("Please say what you want me to remind you.")

        elif "show reminders" in query or "my reminders" in query:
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

        # General Q&A
        elif "question" in query or "calculate" in query or "what is" in query:
            speak("What would you like to calculate?")
            question = take_command()
            if not question:
                speak("Please repeat the question.")
                continue
            try:
                result = client.query(question)
                answer = next(result.results).text
                speak(answer)
            except Exception:
                try:
                    expr = question.lower().replace("plus", "+")\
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

        # Exit
        elif "exit" in query or "stop" in query or "bye" in query:
            speak("Goodbye!")
            break

        else:
            speak("Sorry, I didn't understand that. Try again.")
