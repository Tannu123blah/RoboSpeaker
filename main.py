# Import os module to run macOS system commands like 'say' and 'open'
import os

# Import datetime class to get current date and time
from datetime import datetime


# -------------------------------
# TEXT TO SPEECH FUNCTION
# -------------------------------
def speak(text, rate=180, voice="Alex"):
    """
    Makes Jarvis speak the given text
    """
    os.system(f'say -v {voice} -r {rate} "{text}"')


# -------------------------------
# TIME FUNCTION
# -------------------------------
def get_time():
    return datetime.now().strftime("%I:%M %p")


# -------------------------------
# DATE FUNCTION
# -------------------------------
def get_date():
    return datetime.now().strftime("%A, %d %B %Y")


# -------------------------------
# JOKE FUNCTION (simple)
# -------------------------------
def tell_joke():
    return "Why do programmers prefer dark mode? Because light attracts bugs."


# -------------------------------
# MAIN PROGRAM
# -------------------------------
def main():

    user_name = None  # variable to store user's name

    speak("Hello user. Jarvis is now online.")

    while True:

        user_input = input("You: ").lower().strip()

        # -------------------------------
        # NATURAL LANGUAGE COMMANDS
        # -------------------------------

        if "time" in user_input:
            speak(f"The time is {get_time()}")

        elif "date" in user_input:
            speak(f"Today is {get_date()}")

        elif "day" in user_input:
            speak(f"Today is {datetime.now().strftime('%A')}")

        elif "who are you" in user_input:
            speak("I am Jarvis. A simple assistant built using Python.")

        elif "my name is" in user_input:
            # Extract name from sentence
            user_name = user_input.replace("my name is", "").strip()
            speak(f"Nice to meet you {user_name}")

        elif "what is my name" in user_input:
            if user_name:
                speak(f"Your name is {user_name}")
            else:
                speak("I do not know your name yet.")

        # -------------------------------
        # EXACT COMMANDS (match-case)
        # -------------------------------
        else:
            match user_input:

                case "open chrome":
                    speak("Opening Google Chrome")
                    os.system("open -a 'Google Chrome'")

                case "open vscode":
                    speak("Opening Visual Studio Code")
                    os.system("open -a 'Visual Studio Code'")

                case "open finder":
                    speak("Opening Finder")
                    os.system("open .")



                case "joke":
                    speak(tell_joke())

                case "help":
                    speak(
                        "I can tell time, date, day, remember your name, "
                        "open applications, tell jokes, and exit."
                    )

                case "exit":
                    speak("Goodbye. Have a nice day.")
                    break

                case _:
                    speak(user_input)


# -------------------------------
# PYTHON ENTRY POINT
# -------------------------------
if __name__ == "__main__":
    main()
