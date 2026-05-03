from google import genai
import os
from dotenv import load_dotenv

load_dotenv()
if not os.getenv("GEMINI_API_KEY"):
    load_dotenv("../.env")

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

try:
    for m in client.models.list():
        print(f"Model: {m}")
except Exception as e:
    print(f"Error: {e}")
