# VoiceAssistant 🎙️

A Python-based personal voice assistant that can perform tasks like searching the web, playing YouTube videos, answering questions, setting reminders, and more — all using simple voice commands.

🚀 Features
- Speech Recognition: Understands and processes your spoken commands. 
- Text-to-Speech: Responds to you with a natural-sounding voice.
- Wikipedia Search: Fetches quick facts from Wikipedia.
- YouTube Control: Plays videos or searches on YouTube.
- Reminders: Set and manage reminders locally.
- Calculations & Answers: Uses WolframAlpha API for math and factual queries.
- Custom Commands: Extend the assistant with your own functions.

 🛠️ Technologies Used
- Python 3.x
- [SpeechRecognition](https://pypi.org/project/SpeechRecognition/)
- [pyttsx3](https://pypi.org/project/pyttsx3/) for TTS
- [wikipedia](https://pypi.org/project/wikipedia/)
- [pywhatkit](https://pypi.org/project/pywhatkit/)
- [wolframalpha](https://pypi.org/project/wolframalpha/)

📦 Installation
1. Clone this repository:

   git clone https://github.com/sridharui/VoiceAssistant.git
   cd VoiceAssistant
Install dependencies:

pip install -r requirements.txt
Set up your API keys (e.g., WolframAlpha) in a .env file.

▶️ Usage
Run the assistant:

python main.py

📁 Project Structure

VoiceAssistant/
│── main.py          # Main script
│── requirements.txt # Dependencies
│── reminders.txt    # Saved reminders
│── .env             # API keys (not committed to GitHub)
│── .gitignore
└── README.md
