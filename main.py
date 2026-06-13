import datetime
import threading
import time
import webbrowser

from assistant import speak, listen
from weather import get_weather
from news import get_news
from reminder import add_reminder, check_reminders

def reminder_service():

    while True:
        check_reminders()
        time.sleep(10)

threading.Thread(
    target=reminder_service,
    daemon=True
).start()

speak("Hello. I am your voice assistant.")
speak("Testing speech one")
speak("Testing speech two")
speak("Testing speech three")   

while True:

    command = listen()
    print("Command received:", command)

    if not command:
        continue

    # EXIT

    if "exit" in command or "stop" in command:

        speak("Goodbye")
        break

    # TIME

    elif "time" in command:

        current = datetime.datetime.now().strftime("%I:%M %p")

        speak(f"The time is {current}")

    # WEATHER

    elif "weather" in command:

        speak("Tell me city name")

        city = listen()
        print("City:", city) 

        result = get_weather(city)

        speak(result)

    # NEWS

    elif "news" in command or "headlines" in command or "today top" in command:

        headlines = get_news()

        speak("Today's top headlines")

        for headline in headlines:
            speak(headline)

    # GOOGLE

    elif "open google" in command:

        webbrowser.open("https://www.google.com")

        speak("Opening Google")

    # YOUTUBE

    elif "open youtube" in command:

        webbrowser.open("https://www.youtube.com")

        speak("Opening YouTube")

    # REMINDER

    elif "set reminder" in command:

        speak("What should I remind you?")

        task = listen()

        speak("How many minutes?")

        mins = listen()

        try:

            minutes = int(mins)

            add_reminder(task, minutes)

            speak("Reminder set successfully")

        except:

            speak("Invalid minutes")

    else:

        speak("I did not understand.")