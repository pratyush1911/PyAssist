import speech_recognition as sr
import webbrowser
import pyttsx3
import google.cloud.speech
import musicLibrary
import requests
import pyaudio
import pyautogui

    

recognizer = sr.Recognizer()
engine = pyttsx3.init()
newsAPI = "2a0320180efa4c4d989c45bb41fcb832"  # Replace with your actual API key 

def close_tab(c):
    if"close window" in c.lower():
        speak("Closed Sir")
        pyautogui.hotkey('ctrl' , 'W')

def speak(text):
    engine.say(text)
    engine.runAndWait()

def processcommand(c):
    if "open google" in c.lower():
        speak("opening google")
        webbrowser.open("https://www.google.com")

    elif "open youtube" in c.lower(): 
        speak("opening youtube")
        webbrowser.open("https://www.youtube.com")
    
    elif "open linkedin" in c.lower():
        speak("opening linkedin")
        webbrowser.open("https://www.linkedin.com")

    elif "open wikipedia" in c.lower():
        speak("opening wikipedia")
        webbrowser.open("https://www.wikipedia.org")

    elif "facebook" in c.lower():   
        speak("opening facebook")
        webbrowser.open("https://www.facebook.com")

    elif "open instagram" in c.lower():
        speak("opening instagram")
        webbrowser.open("https://www.instagram.com")

    elif "open twitter" in c.lower():   
        speak("opening twitter")
        webbrowser.open("https://www.twitter.com")

    elif c.lower().startswith("play"):
        song=c.lower().split(" ")[1]
        link = musicLibrary.music[song]

    elif "news" in c.lower():
        r=requests.get("https://newsapi.org/v2/top-headlines?country=us&apiKey=2a0320180")
        if r.status_code == 200:
            speak("Here are the top headlines")
            data = r.json()

            articles = data.get('articles', [])
            for article in articles:
                print(article['title'])
                speak(article['title'])

        else:
            #let open ai handle the request
            speak("Let me ask my friend, OPenAI")



if __name__ == "__main__":
    speak("you fucking cunt again?????")
    while True:
        r = sr.Recognizer()

        print("Listening for commands...")
        # Use the microphone as the audio source
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source)

            word = r.recognize_google(audio) 
            if(word.lower()=="jarvis"): # Recognize speech using Google Web Speech API
                speak("You called me, sir")
                with sr.Microphone()as source:
                    print("Listening for commands...")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)
                    processcommand(command)


        except Exception as e:
            print(f"Error: {e}")
            speak("Sorry, I didn't understand that. Please try again.")
           
