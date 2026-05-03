import json
import os
from dotenv import load_dotenv

def load_papers(filepath):
    """Loads JSON data for the papers."""
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def get_api_key():
    """Retrieves the Gemini API key from the root directory .env file."""
    dotenv_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), '.env')
    load_dotenv(dotenv_path)
    return os.environ.get("GEMINI_API_KEY")

def search_papers_by_keyword(papers, keyword):
    """Simple keyword matching for titles and categories."""
    keyword = keyword.lower()
    return [p for p in papers if keyword in p['title'].lower() or keyword in p['category'].lower()]
