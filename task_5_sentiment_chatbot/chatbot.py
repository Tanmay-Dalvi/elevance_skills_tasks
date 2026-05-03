"""
chatbot.py
Handles communication with Gemini API.
Tone of the response is shaped by the detected sentiment.
Mirrors the exact SDK + model used in task_1 and task_4.
"""

import time
from google import genai  # type: ignore


# Tone instructions injected into the system prompt based on sentiment
TONE_INSTRUCTIONS = {
    "positive": (
        "The user seems to be in a great mood. Respond in a warm, enthusiastic, "
        "and friendly tone. Match their positive energy and keep the conversation upbeat."
    ),
    "negative": (
        "The user seems to be feeling down or frustrated. Respond with empathy, "
        "kindness, and emotional support. Be gentle, validating, and reassuring. "
        "Avoid being dismissive or overly cheerful."
    ),
    "neutral": (
        "The user's message is neutral in tone. Respond in a helpful, clear, "
        "and professional manner. Be informative and polite."
    ),
}

BASE_SYSTEM_PROMPT = (
    "You are a helpful, emotionally-intelligent AI assistant. "
    "You adapt your communication style to match the user's emotional state. "
    "Always be respectful, human-like, and concise. Avoid unnecessary jargon."
)


class SentimentChatbot:
    """Chatbot that adapts its tone based on the user's sentiment."""
    
    MODEL_ID = "gemini-2.5-flash"   # same model used in task_1 and task_4

    def __init__(self, api_key: str):
        self.client = genai.Client(api_key=api_key)
        self.model_id = self.MODEL_ID

    def _build_prompt(self, user_message: str, sentiment_label: str) -> str:
        tone_instruction = TONE_INSTRUCTIONS.get(
            sentiment_label, TONE_INSTRUCTIONS["neutral"]
        )
        return (
            f"{BASE_SYSTEM_PROMPT}\n\n"
            f"Tone Guidance: {tone_instruction}\n\n"
            f"User: {user_message}\n\n"
            f"Assistant:"
        )

    def _generate_with_retry(self, prompt: str, max_retries: int = 3, initial_delay: float = 2.0) -> str:
        """Call Gemini API with exponential-backoff retry on transient errors."""
        for attempt in range(max_retries):
            try:
                response = self.client.models.generate_content(
                    model=self.model_id,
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

    def respond(self, user_message: str, sentiment_label: str) -> str:
        """Generate a sentiment-aware response to the user message."""
        prompt = self._build_prompt(user_message, sentiment_label)
        return self._generate_with_retry(prompt)
