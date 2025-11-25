import speech_recognition as sr
import difflib
import pyttsx3
import random

WORDS = ["python", "development", "motivation", "artificial", "intelligence",
         "pronunciation", "challenge", "communication", "technology", "opportunity", "kunal"]

engine = pyttsx3.init()
recognizer = sr.Recognizer()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def similarity(a, b):
    return int(difflib.SequenceMatcher(None, a, b).ratio() * 100)

def main():
    print("\n🎤 English Pronunciation Trainer")
    print("Say the word after hearing it\n")

    word = random.choice(WORDS)
    speak(f"Say the word: {word}")
    print(f"👉 Word to pronounce: {word}")

    with sr.Microphone() as source:
        print("🎧 Listening...")
        audio = recognizer.listen(source)

    try:
        user_speech = recognizer.recognize_google(audio).lower()
        print(f"\n🗣 You said: {user_speech}")

        score = similarity(word, user_speech)
        print(f"\n📊 Pronunciation Match: {score}%")

        if score >= 85:
            print("🔥 Excellent pronunciation!")
        elif score >= 60:
            print("👍 Good try — you're getting there.")
        else:
            print("❗ Keep practicing — you'll improve soon!")

    except:
        print("\n⚠ Couldn't recognize your speech. Try again.")

if __name__ == "__main__":
    main()
