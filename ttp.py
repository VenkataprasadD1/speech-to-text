

# Import libraries
import speech_recognition as sr
import pyaudio
import pyttsx3

# Initialize recognizer and text-to-speech engine
recognizer = sr.Recognizer()
tts_engine = pyttsx3.init()

# Set speaking speed (optional)
tts_engine.setProperty('rate', 150)

# Start capturing voice
with sr.Microphone() as source:
    recognizer.adjust_for_ambient_noise(source, duration=1)
    print("🎤 Speak something...")
    audio = recognizer.listen(source)
    print("🔊 Processing...")

# Try to recognize and speak it out
try:
    text = recognizer.recognize_google(audio)
    print("📝 You said:", text)

    # Speak the text
    tts_engine.say("You said " + text)
    tts_engine.runAndWait()

except sr.UnknownValueError:
    print("❌ Could not understand your voice.")
    tts_engine.say("Sorry, I could not understand what you said.")
    tts_engine.runAndWait()

except sr.RequestError:
    print("⚠️ Network error or Google service unavailable.")
    tts_engine.say("Network error or Google service is unavailable.")
    tts_engine.runAndWait()
