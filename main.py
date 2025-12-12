from voice_interface import speak, listen_for_wake_word, listen_continuous
from agent import run_agent
import time

def main():
    speak("System initialized. Say 'zoro' to activate.")
    
    while True:
        try:
            # 1. Wait for Wake Word
            if listen_for_wake_word("zoro"):
                speak("Yes?")
                # 2. Listen continuously until "Finish"
                user_input = listen_continuous("finish")
                
                if not user_input:
                    continue
                    
                print(f"Processing command: {user_input}")
                
                if "exit" in user_input.lower() or "bye" in user_input.lower():
                    speak("Goodbye!")
                    break
                
                # 3. Process with Agent
                speak("Processing...")
                response = run_agent(user_input)
                speak(response)
            
        except KeyboardInterrupt:
            speak("Goodbye!")
            break
        except Exception as e:
            print(f"An error occurred: {e}")
            speak("Sorry, something went wrong.")

if __name__ == "__main__":
    main()
