import speech_recognition as sr
import pyttsx3

def speak(text):
    """Convert text to speech."""
    try:
        engine = pyttsx3.init()
        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        print(f"Error in speech synthesis: {e}")

def listen_for_wake_word(keyword="zoro"):
    """Listen continuously until the wake word is detected."""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print(f"Waiting for wake word '{keyword}'...")
        r.adjust_for_ambient_noise(source)
        while True:
            try:
                audio = r.listen(source, timeout=1, phrase_time_limit=3)
                text = r.recognize_google(audio).lower()
                print(f"Heard: {text}")
                if keyword in text:
                    return True
            except sr.WaitTimeoutError:
                pass
            except sr.UnknownValueError:
                pass
            except Exception as e:
                print(f"Error in wake word listener: {e}")

def listen_continuous(stop_word="finish"):
    """Listen and accumulate text until the stop word is detected."""
    import re
    r = sr.Recognizer()
    full_text = []
    with sr.Microphone() as source:
        print(f"Listening for command... (Say '{stop_word}' to finish)")
        r.adjust_for_ambient_noise(source)
        
        while True:
            try:
                # Reduced phrase_time_limit to capture "end" quicker if said separately
                audio = r.listen(source, timeout=5, phrase_time_limit=5)
                text = r.recognize_google(audio).lower()
                print(f"Heard chunk: {text}")
                
                # Check for stop word as a distinct word using regex
                if re.search(r'\b' + re.escape(stop_word) + r'\b', text):
                    print(f"Stop word '{stop_word}' detected.")
                    # Remove the stop word from the final text
                    text = re.sub(r'\b' + re.escape(stop_word) + r'\b', '', text).strip()
                    if text:
                        full_text.append(text)
                    break
                
                full_text.append(text)
                
            except sr.WaitTimeoutError:
                pass # Continue listening
            except sr.UnknownValueError:
                print("...") # Just silence
            except Exception as e:
                print(f"Error in listening: {e}")
                break
                
    return " ".join(full_text)

if __name__ == "__main__":
    speak("Voice interface test initiated.")
    user_input = listen()
    if user_input:
        speak(f"You said: {user_input}")
