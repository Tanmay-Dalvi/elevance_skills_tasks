"""
chatbot.py
Gemini API integration for task_6 multilingual chatbot.
Mirrors the exact SDK + model used in task_1 and task_4.
"""

import time
from google import genai  # type: ignore

SYSTEM_PROMPT = (
    "You are a helpful, friendly, and knowledgeable AI assistant. "
    "Answer questions clearly and concisely. "
    "Be natural, polite, and avoid unnecessary jargon."
)


class MultilingualChatbot:
    """Chatbot capable of generating responses to multilingual input."""
    
    MODEL_ID = "gemini-2.5-flash"   # same as task_1 and task_4

    def __init__(self, api_key: str):
        self.client = genai.Client(api_key=api_key)

    def generate_response(self, english_message: str) -> str:
        """
        Generate a response for the given English text.
        Input and output are always in English;
        translation to/from user language is handled by language_utils.
        """
        prompt = f"{SYSTEM_PROMPT}\n\nUser: {english_message}\n\nAssistant:"
        return self._call_with_retry(prompt)

    def _call_with_retry(
        self, prompt: str, max_retries: int = 3, initial_delay: float = 2.0
    ) -> str:
        """Call Gemini with exponential-backoff retry (mirrors task_4 pattern)."""
        for attempt in range(max_retries):
            try:
                response = self.client.models.generate_content(
                    model=self.MODEL_ID,
                    contents=prompt,
                )
                return response.text
            except Exception as e:
                error_msg = str(e).upper()
                if (
                    "503" in error_msg or "UNAVAILABLE" in error_msg or "DEMAND" in error_msg
                ) and attempt < max_retries - 1:
                    time.sleep(initial_delay * (2 ** attempt))
                    continue
                return f"⚠️ Error communicating with Gemini API: {e}"
        return "⚠️ Failed to get a response after multiple attempts."
