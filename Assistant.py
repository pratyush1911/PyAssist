import speech_recognition as sr
import webbrowser
import pyttsx3
import pyautogui
import requests
import datetime
import os
import psutil
import random

# -------------------- INITIAL SETUP --------------------
engine = pyttsx3.init()
recognizer = sr.Recognizer()
engine.setProperty('rate', 175)
engine.setProperty('volume', 1.0)

# -------------------- SPEAK FUNCTION --------------------
def speak(text):
    print(f"JARVIS: {text}")
    engine.say(text)
    engine.runAndWait()

# -------------------- LISTEN FUNCTION --------------------
def listen():
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        print("🎤 Listening...")
        audio = recognizer.listen(source, phrase_time_limit=5)
    try:
        command = recognizer.recognize_google(audio)
        print(f"You said: {command}\n")
        return command.lower()
    except sr.UnknownValueError:
        return ""
    except sr.RequestError:
        speak("Network error.")
        return ""

# -------------------- COMMANDS --------------------
def open_website(name, url):
    speak(f"Opening {name}")
    webbrowser.open(url)

def close_tab():
    speak("Closing tab, sir.")
    pyautogui.hotkey('ctrl', 'w')

def get_time():
    current_time = datetime.datetime.now().strftime("%I:%M %p")
    speak(f"The time is {current_time}")

def get_date():
    today = datetime.date.today()
    speak(f"Today's date is {today.strftime('%B %d, %Y')}")

def system_status():
    battery = psutil.sensors_battery()
    if battery:
        speak(f"Battery at {battery.percent} percent.")
    cpu = psutil.cpu_percent()
    speak(f"CPU usage is {cpu} percent.")

def tell_joke():
    jokes = [
        "Why do programmers prefer dark mode? Because light attracts bugs.",
        "Why did the computer get cold? It forgot to close its Windows.",
        "I told my computer I needed a break, and it said: no problem, I'll go to sleep."
    ]
    speak(random.choice(jokes))

def get_weather():
    city = "Jaipur"  # change to your location
    api_key = "ecc94846dd8645a7a37192058251610"
    url = f"http://api.weatherapi.com/v1/current.json?key={api_key}&q={city}"
    try:
        res = requests.get(url)
        data = res.json()
        condition = data['current']['condition']['text']
        temp = data['current']['temp_c']
        speak(f"It is currently {condition} in {city} with {temp} degrees Celsius.")
    except:
        speak("I couldn't fetch the weather right now.")

def open_app(app_name):
    apps = {
        "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        "notepad": "notepad.exe",
        "vscode": r"C:\Users\<YOUR-USERNAME>\AppData\Local\Programs\Microsoft VS Code\Code.exe",
        "spotify": r"C:\Users\<YOUR-USERNAME>\AppData\Roaming\Spotify\Spotify.exe",
    }
    if app_name in apps:
        speak(f"Opening {app_name}")
        os.startfile(apps[app_name])
    else:
        speak("App not found in my list.")

# -------------------- COMMAND PROCESSOR --------------------
def process_command(command):
    if "open google" in command:
        open_website("Google", "https://www.google.com")

    elif "open youtube" in command:
        open_website("YouTube", "https://www.youtube.com")

    elif "open linkedin" in command:
        open_website("LinkedIn", "https://www.linkedin.com")

    elif "open instagram" in command:
        open_website("Instagram", "https://www.instagram.com")

    elif "close tab" in command or "close window" in command:
        close_tab()

    elif "time" in command:
        get_time()

    elif "date" in command:
        get_date()

    elif "system" in command or "battery" in command:
        system_status()

    elif "joke" in command:
        tell_joke()

    elif "weather" in command:
        get_weather()

    elif "open" in command:
        name = command.replace("open", "").strip()
        open_app(name)

    elif "stop" in command or "exit" in command or "sleep" in command:
        speak("Goodbye sir.")
        exit()

    else:
        speak("Sorry, I didn't catch that.")

# -------------------- MAIN LOOP --------------------
if __name__ == "__main__":
    speak("Jarvis online and ready.")
    while True:
        print("\nSay 'Jarvis' to activate...")
        wake_word = listen()

        if "jarvis" in wake_word:
            speak("Yes sir?")
            command = listen()
            if command:
                process_command(command)
