from google import genai
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

print("Available models for generateContent:")
for m in client.models.list():
    if "generateContent" in getattr(m, 'supported_generation_methods', getattr(m, 'supported_methods', [])) or "generateContent" in str(m):
        print(m.name)
