import os
from google import genai
from google.genai import types
from maus_ai.core.prompt import VLADEK_SYSTEM_PROMPT
from maus_ai.core.memory import ContextManager
from dotenv import load_dotenv

load_dotenv()

class MausEngine:
    """
    Core Engine for Maus-AI using the Google GenAI SDK (Gemini).
    """
    def __init__(self):
        self.client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
        self.model = "gemini-2.5-flash"
        self.memory = ContextManager()

    def generate_response(self, user_input: str) -> str:
        """
        Sends the user input along with the conversational context to Gemini.
        """
        self.memory.add_message("user", user_input)
        
        contents = []
        for msg in self.memory.get_context():
            role = "user" if msg["role"] == "user" else "model"
            contents.append(types.Content(role=role, parts=[types.Part.from_text(msg["content"])]))
            
        response = self.client.models.generate_content(
            model=self.model,
            contents=contents,
            config=types.GenerateContentConfig(
                system_instruction=VLADEK_SYSTEM_PROMPT,
                max_output_tokens=4096,
                temperature=0.0
            )
        )
        
        assistant_reply = response.text
        self.memory.add_message("assistant", assistant_reply)
        
        return assistant_reply
