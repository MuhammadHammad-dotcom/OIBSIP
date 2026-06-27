

"""
Oasis Infobyte Internship - Task 1: Voice Assistant
Author: Muhammad Hammad
Domain: Python Programming
"""

import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import sys

class VoiceAssistant:
    def __init__(self):
        # Initialize the text-to-speech engine
        self.speech_engine = pyttsx3.init()
        
        # Adjust properties for a more natural human-like voice
        self.speech_engine.setProperty('rate', 175)     # Speech speed rate
        self.speech_engine.setProperty('volume', 0.9)    # Volume level (0.0 to 1.0)

    def speak(self, text_message):
        """Handles the vocal output of the assistant"""
        print(f"\n[Assistant]: {text_message}")
        self.speech_engine.say(text_message)
        self.speech_engine.runAndWait()

    def capture_voice(self):
        """Captures audio from the microphone and converts it to text"""
        recognizer = sr.Recognizer()
        
        with sr.Microphone() as source:
            print("\nListening... (You can speak now)")
            # Adjust dynamically for ambient background noise
            recognizer.adjust_for_ambient_noise(source, duration=0.8)
            audio_data = recognizer.listen(source)

        try:
            print("Processing voice input...")
            # Utilizing Google Speech Recognition API
            user_query = recognizer.recognize_google(audio_data, language='en-US')
            print(f"[You]: {user_query}")
            return user_query.lower()
            
        except sr.UnknownValueError:
            print("[System Notice]: System could not understand the audio clearly.")
            return ""
        except sr.RequestError:
            self.speak("Network connection error. Please check your internet connection.")
            return ""

    def process_commands(self):
        """Main logical handler to execute tasks based on user keywords"""
        self.speak("System initialized. Hello Hammad, how can I assist you today?")
        
        while True:
            command = self.capture_voice()
            
            if not command:
                continue

            # 1. Greeting Command
            if 'hello' in command or 'hey' in command:
                self.speak("Hey there! Hope your day is going fantastic.")

            # 2. Time & Date Information
            elif 'time' in command or 'date' in command:
                current_moment = datetime.datetime.now()
                formatted_time = current_moment.strftime("%I:%M %p")
                formatted_date = current_moment.strftime("%A, %B %d")
                self.speak(f"Currently, it is {formatted_time} on {formatted_date}.")

            # 3. Dynamic Google Search Execution
            elif 'search' in command or 'find' in command:
                self.speak("What specific topic should I look up on Google?")
                search_target = self.capture_voice()
                
                if search_target:
                    search_url = f"https://www.google.com/search?q={search_target}"
                    self.speak(f"Searching Google for: '{search_target}'. Opening tab now.")
                    webbrowser.open(search_url)
                else:
                    self.speak("Search cancelled due to invalid input.")

            # 4. Graceful Shutdown
            elif 'exit' in command or 'stop' in command or 'goodbye' in command:
                self.speak("Shutting down the assistant. Have a productive day ahead!")
                sys.exit()
                
            else:
                print("[System Logs]: No matching keyword found. Listening again...")

if __name__ == "__main__":
    assistant_app = VoiceAssistant()
    assistant_app.process_commands()