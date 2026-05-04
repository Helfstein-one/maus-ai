import os
import sys
from maus_ai.ui.terminal import display_welcome, print_user, print_maus
from maus_ai.core.engine import MausEngine

def main():
    display_welcome()
    
    if not os.getenv("GEMINI_API_KEY"):
        print_maus("ERROR: GEMINI_API_KEY not found in environment. Survival compromised. Exiting.")
        sys.exit(1)

    engine = MausEngine()
    
    while True:
        try:
            user_input = input("\n> ")
            if user_input.lower() in ["exit", "quit"]:
                print_maus("Terminating session. Stay resilient.")
                break
            
            if not user_input.strip():
                continue
                
            response = engine.generate_response(user_input)
            print_maus(response)
            
        except KeyboardInterrupt:
            print_maus("\nForced termination detected. Exiting.")
            break
        except Exception as e:
            print_maus(f"**CRITICAL ERROR:** {str(e)}")

if __name__ == "__main__":
    main()
