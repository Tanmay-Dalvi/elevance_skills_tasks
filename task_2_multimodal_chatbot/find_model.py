from google import genai
import os
from dotenv import load_dotenv

load_dotenv()
if not os.getenv("GEMINI_API_KEY"):
    load_dotenv("../.env")

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

try:
    flash_models = [m.name for m in client.models.list() if 'flash' in m.name.lower()]
    if flash_models:
        print(f"TOP_FLASH_MODEL={flash_models[0].replace('models/', '')}")
    else:
        print("NO_FLASH_MODELS_FOUND")
except Exception as e:
    print(f"Error: {e}")
