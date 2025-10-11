import speech_recognition as sr
import pyttsx3
import os
import webbrowser
import subprocess
import pyautogui
import time
import datetime
import sys


engine = pyttsx3.init()
engine.setProperty('rate', 170)
engine.setProperty('volume', 1.0)

def speak(text):
    print(f"Jarvis: {text}")
    engine.say(text)
    engine.runAndWait()
    engine.stop()  

def listen_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎧 Listening...")
        r.pause_threshold = 0.8
        audio = r.listen(source)
    try:
        command = r.recognize_google(audio).lower()
        print(f"You said: {command}")
        return command
    except sr.UnknownValueError:
        print("Didn't catch that.")
        return ""
    except sr.RequestError:
        speak("Network error, please check your internet.")
        return ""

def open_app(command):
    if "chrome" in command or "browser" in command:
        speak("Opening Chrome browser.")
        os.startfile("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe")

    elif "notepad" in command:
        speak("Opening Notepad.")
        os.system("notepad")

    elif "calculator" in command:
        speak("Opening Calculator.")
        subprocess.Popen("calc.exe")

    elif "vs code" in command:
        speak("Opening Visual Studio Code.")
        os.startfile(r"C:\Users\%USERNAME%\AppData\Local\Programs\Microsoft VS Code\Code.exe")

    else:
        speak("I couldn't find that app.")

def open_website(command):
    if "youtube" in command:
        speak("Opening YouTube.")
        webbrowser.open("https://www.youtube.com")

    elif "google" in command:
        speak("Opening Google.")
        webbrowser.open("https://www.google.com")

    elif "github" in command:
        speak("Opening GitHub.")
        webbrowser.open("https://github.com")

    elif "facebook" in command:
        speak("Opening Facebook.")
        webbrowser.open("https://facebook.com")

    else:
        speak("That website isn’t in my list yet.")

def tell_time():
    now = datetime.datetime.now().strftime("%I:%M %p")
    speak(f"The time is {now}.")

def tell_date():
    today = datetime.date.today().strftime("%B %d, %Y")
    speak(f"Today is {today}.")


def handle_command(cmd):
    if any(app in cmd for app in ["chrome", "browser", "notepad", "calculator", "vs code"]):
        open_app(cmd)
    elif any(site in cmd for site in ["youtube", "google", "github", "facebook"]):
        open_website(cmd)
    elif "time" in cmd:
        tell_time()
    elif "date" in cmd:
        tell_date()
    elif "screenshot" in cmd:
        speak("Taking screenshot...")
        t = time.strftime("%Y%m%d_%H%M%S")
        fname = f"screenshot_{t}.png"
        pyautogui.screenshot(fname)
        speak(f"Screenshot saved as {fname}.")
    elif any(word in cmd for word in ["shutdown", "exit", "bye", "stop"]):
        speak("Turning myself off. Goodbye Aatish.")
        sys.exit(0)
    else:
        speak("Sorry, I didn’t understand that.")


def main():
    speak("Jarvis Lite online. How can I help you, Aatish?")
    while True:
        cmd = listen_command()
        if cmd:
            handle_command(cmd)

if __name__ == "__main__":
    main()
