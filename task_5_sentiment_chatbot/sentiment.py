"""
sentiment.py
Handles sentiment detection using TextBlob.
Returns a sentiment label: 'positive', 'negative', or 'neutral'.
"""

from textblob import TextBlob  # type: ignore


def analyze_sentiment(text: str) -> dict:
    """
    Analyze the sentiment of the given text.

    Returns a dict with:
        - label: 'positive' | 'negative' | 'neutral'
        - polarity: float between -1 and 1
        - emoji: a matching emoji for display
        - color: a CSS-friendly color string
    """
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity  # -1 (very negative) to 1 (very positive)

    if polarity > 0.1:
        label = "positive"
        emoji = "😊"
        color = "#4CAF50"        # green
    elif polarity < -0.1:
        label = "negative"
        emoji = "😔"
        color = "#F44336"        # red
    else:
        label = "neutral"
        emoji = "😐"
        color = "#FF9800"        # amber

    return {
        "label": label,
        "polarity": round(polarity, 3),
        "emoji": emoji,
        "color": color,
    }
