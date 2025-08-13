import speech_recognition as sr
import pyttsx3
import wikipedia
import pywhatkit
from datetime import datetime
import wolframalpha
import os
import subprocess
import platform
import logging

# Setup Logging
logging.basicConfig(filename="assistant.log", level=logging.ERROR)

# Initialize Text-to-Speech
engine = pyttsx3.init()
engine.setProperty('rate', 165)
engine.setProperty('volume', 1.0)

# WolframAlpha Setup
app_id = "L6JWAH-TXV943EQRP"
client = wolframalpha.Client(app_id)

# App paths dictionary (Add more apps here)
apps = {
    "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "notepad": r"C:\Windows\System32\notepad.exe",
    "calculator": r"C:\Windows\System32\calc.exe",
    "word": r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE",
    "excel": r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE",
    "vscode": r"C:\Users\YourUserName\AppData\Local\Programs\Microsoft VS Code\Code.exe"
}

def speak(text):
    print(f"Mini: {text}")
    engine.say(text)
    engine.runAndWait()

def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.pause_threshold = 0.8
        r.adjust_for_ambient_noise(source, duration=0.5)
        print("Listening...")
        audio = r.listen(source)

    try:
        print("Recognizing...")
        command = r.recognize_google(audio, language="en-US")
        print(f"You said: {command}")
        return command.lower().strip()
    except sr.UnknownValueError:
        speak("Sorry, I didn't catch that.")
        return ""
    except sr.RequestError:
        speak("Speech service is unavailable.")
        return ""

def open_application(app_name):
    app_name = app_name.strip()
    if app_name in apps:
        try:
            if platform.system() == "Windows":
                os.startfile(apps[app_name])
            elif platform.system() == "Darwin":  # MacOS
                subprocess.Popen(["open", apps[app_name]])
            else:  # Linux
                subprocess.Popen([apps[app_name]])
            speak(f"Opening {app_name}")
        except Exception as e:
            speak(f"Sorry, I couldn't open {app_name}.")
            logging.error("Open App Error: %s", e)
    else:
        speak(f"I don't know where {app_name} is installed. Please add it to my list.")

def run_mini():
    speak("Hello, how can I assist you today?")

    while True:
        query = take_command()
        if not query:
            continue

        # Exit Command
        if any(word in query for word in ["exit", "stop", "bye"]):
            speak("Goodbye!")
            break

        # Open Applications
        elif query.startswith("open "):
            app_name = query.replace("open", "").strip()
            if app_name:
                open_application(app_name)
            else:
                speak("Please tell me the name of the application you want to open.")

        # Name-related queries
        elif any(phrase in query for phrase in ["your name", "what is your name", "ur name", "name please"]) or (
             "name" in query and ("your" in query or "what" in query)):
            speak("My name is Mini, developed by Sridhar Sanapala, a CSE student at Satya Institute of Technology and Management.")

        # Identity-related queries
        elif any(phrase in query for phrase in ["who are you", "who r u", "hu r u"]) or (
             "who" in query and "you" in query):
            speak("I am Mini, a Voice Assistant developed using Python by Sridhar Sanapala, a CSE student at Satya Institute of Technology and Management.")

        elif "time" in query:
            current_time = datetime.now().strftime("%I:%M %p")
            speak(f"The time is {current_time}")

        elif "date" in query:
            today = datetime.now().strftime("%A, %B %d, %Y")
            speak(f"Today is {today}")

        elif any(word in query for word in ["search", "look up", "find about", "google"]):
            search_query = query
            for word in ["search", "look up", "find about", "google"]:
                search_query = search_query.replace(word, "")
            search_query = search_query.strip()
            if search_query:
                speak(f"Searching for {search_query}")
                pywhatkit.search(search_query)
            else:
                speak("Please specify something to search for.")

        elif "wikipedia" in query:
            topic = query.replace("wikipedia", "").strip()
            if topic:
                speak(f"Searching Wikipedia for {topic}")
                try:
                    summary = wikipedia.summary(topic, sentences=2)
                    speak(summary)
                except wikipedia.exceptions.DisambiguationError as e:
                    speak(f"The topic is ambiguous. Did you mean: {', '.join(e.options[:3])}?")
                except wikipedia.exceptions.PageError:
                    speak("Sorry, the page does not exist on Wikipedia.")
                except Exception as e:
                    speak("An error occurred while searching Wikipedia.")
                    logging.error("Wikipedia Error: %s", e)
            else:
                speak("Please say a topic to search on Wikipedia.")

        # Play Song on YouTube
        elif any(phrase in query for phrase in ["play song", "play music", "song", "on youtube"]):
            song = query.replace("play", "").replace("song", "").replace("music", "").replace("on youtube", "").strip()
            if not song:
                speak("Which song should I play on YouTube?")
                song = take_command()
                if not song:
                    speak("Sorry, I still didn't catch the song name.")
                    continue
            speak(f"Playing {song} on YouTube...")
            pywhatkit.playonyt(song)

        elif "remind me to" in query:
            task = query.replace("remind me to", "").strip()
            if task:
                with open("reminders.txt", "a") as file:
                    file.write(task + "\n")
                speak(f"I've added '{task}' to your reminders.")
            else:
                speak("What should I remind you about?")

        elif "reminders" in query:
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

        elif "hello" in query or "hi" in query:
            speak("Hi there! How can I help you?")

        # Math / Questions
        elif (
            "calculate" in query or "what is" in query or "question" in query or
            any(op in query for op in ["plus", "minus", "multiply", "divided", "mod", "modulus", "power", "+", "-", "*", "/", "%", "**"])
        ):
            speak("What would you like to calculate?")
            question = take_command()
            if not question:
                continue
            try:
                res = client.query(question)
                answer = next(res.results).text
                speak(f"The answer is {answer}")
            except Exception:
                try:
                    expr = question.lower()
                    expr = expr.replace("plus", "+") \
                               .replace("minus", "-") \
                               .replace("multiply", "*") \
                               .replace("multiplied by", "*") \
                               .replace("times", "*") \
                               .replace("divide", "/") \
                               .replace("divided by", "/") \
                               .replace("modulus", "%") \
                               .replace("mod", "%") \
                               .replace("to the power of", "**") \
                               .replace("power", "**")
                    result = eval(expr)
                    speak(f"The answer is {result}")
                except Exception as err:
                    speak("Sorry, I couldn't calculate that.")
                    logging.error("Fallback Calculation Error: %s", err)

        else:
            speak("Sorry, I didn't understand that. Please try again.")

if __name__ == "__main__":
    run_mini()
