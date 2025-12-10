import webbrowser
import wikipedia
import datetime
import pyttsx3
import speech_recognition as sr
import time

class OnixAssistant:

    def __init__(self):
        hour = int(datetime.datetime.now().hour)

        if 4 <= hour < 12:
            greet = "Good morning!"
        elif 12 <= hour < 17:
            greet = "Good afternoon!"
        elif 17 <= hour < 21:
            greet = "Good evening!"
        else:
            greet = "Hello!"

        print(greet + " I am Onix, your personal assistant. How can I help you today?")
        self.speak(greet + " I am Onix, your personal assistant. How can I help you today?")

    # ------------ SPEAK FUNCTION ------------
    def speak(self,text):
        engine = pyttsx3.init()
        engine.setProperty('rate', 170)
        engine.setProperty('volume', 1)
        engine.say(text)
        engine.runAndWait()
        engine.stop()
        time.sleep(0.2)

    # ------------ LISTEN FUNCTION ------------
    def take_command(self):
        r = sr.Recognizer()

        with sr.Microphone() as source:
            print('Listening...')
            r.pause_threshold = 1
            r.energy_threshold = 300
            audio = r.listen(source, phrase_time_limit=5)

        try:
            print('Recognizing...')
            query = r.recognize_google(audio, language='en-IN')
            print(f"You said: {query}")
            return query.lower()

        except Exception:
            print("Sorry, I didn't understand. Say again...")
            return "none"

    # ------------ MAIN ASSISTANT ------------
    def main(self):
        while True:
            command = self.take_command()

            if command == "none":
                continue

            # ---------- OPEN WEBSITES ----------
            if "open youtube" in command:
                print("Opening YouTube")
                self.speak("Opening YouTube")
                webbrowser.open("https://www.youtube.com/")

            elif "open google" in command:
                print("Opening Google")
                self.speak("Opening Google")
                webbrowser.open("https://www.google.com/")

            elif "open instagram" in command:
                print("Opening Instagram")
                self.speak("Opening Instagram")
                webbrowser.open("https://www.instagram.com/")

            # ---------- PLAY MUSIC ----------
            elif "play finding her" in command:
                print("Opening Spotify")
                self.speak("Opening Spotify")
                webbrowser.open("https://open.spotify.com/track/2sQsgq7QJqGCJ1HsZcORvT")

            elif "play aarti" in command:
                print("Opening Spotify")
                self.speak("Opening Spotify")
                webbrowser.open("https://open.spotify.com/track/0DXTuR1Q1NFffjtbjbs4gJ")

            # ---------- SHOW TIME ----------
            elif "show time" in command or "the time" in command:
                current_time = datetime.datetime.now().strftime("%I:%M %p")
                print(f"time is {current_time}")
                self.speak(f"The time is {current_time}")

            # ---------- WIKIPEDIA SEARCH (FAST + ACCURATE) ----------
            elif "search" in command or "who is" in command or "what is" in command:
                print("Searching Wikipedia...")
                self.speak("Searching Wikipedia")

                query = (
                    command.replace("search", "")
                    .replace("who is", "")
                    .replace("what is", "")
                    .strip()
                )

                if query == "":
                    self.speak("Please tell me what to search for.")
                    continue

                try:
                    wikipedia.set_lang("en")
                    results = wikipedia.search(query)

                    if not results:
                        self.speak("I could not find anything. Please try another query.")
                        continue

                    page_title = results[0]
                    result = wikipedia.summary(page_title, sentences=2)

                    print(result)
                    self.speak(result)

                except Exception as e:
                    print("Wikipedia Error:", e)
                    self.speak("Sorry, I cannot find information right now.")

            # ---------- EXIT ----------
            elif "exit" in command or "quit" in command or "stop" in command:
                print("Goodbye! Have a great day.")
                self.speak("Goodbye! Have a great day.")
                time.sleep(1)
                break

            # ---------- FALLBACK ----------
            else:
                print("I did not understand that. Please say again.")
                self.speak("I did not understand that. Please say again.")


# ------------ RUN PROGRAM ------------
if __name__ == "__main__":
     ox = OnixAssistant()
     ox.main()