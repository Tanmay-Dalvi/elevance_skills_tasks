"""
language_utils.py
Handles automatic language detection and translation.
Uses: langdetect + deep-translator (reliable Google Translate wrapper)
"""

from langdetect import detect, DetectorFactory  # type: ignore
from deep_translator import GoogleTranslator  # type: ignore

# Seed for consistent detection results
DetectorFactory.seed = 0

# Supported language metadata: code -> (name, flag emoji)
LANGUAGES = {
    "en": ("English",               "🇬🇧"),
    "hi": ("Hindi",                 "🇮🇳"),
    "mr": ("Marathi",               "🇮🇳"),
    "es": ("Spanish",               "🇪🇸"),
    "fr": ("French",                "🇫🇷"),
    "de": ("German",                "🇩🇪"),
    "it": ("Italian",               "🇮🇹"),
    "pt": ("Portuguese",            "🇵🇹"),
    "ja": ("Japanese",              "🇯🇵"),
    "ko": ("Korean",                "🇰🇷"),
    "zh-cn": ("Chinese (Simplified)", "🇨🇳"),
    "ar": ("Arabic",                "🇸🇦"),
    "ru": ("Russian",               "🇷🇺"),
}


def detect_language(text: str) -> dict:
    """
    Detect the language of the given text.
    Returns dict with: code, name, flag
    """
    try:
        code = detect(text)
        # langdetect uses 'zh-cn' for Chinese; normalise common variants
        if code.startswith("zh"):
            code = "zh-cn"
        name, flag = LANGUAGES.get(code, (code.upper(), "🌐"))
        return {"code": code, "name": name, "flag": flag}
    except Exception:
        return {"code": "en", "name": "English", "flag": "🇬🇧"}


def translate_to_english(text: str, source_code: str) -> str:
    """Translate text from source_code to English. No-op if already English."""
    if source_code == "en":
        return text
    try:
        return GoogleTranslator(source=source_code, target="en").translate(text)
    except Exception:
        return text  # fall back to original if translation fails


def translate_from_english(text: str, target_code: str) -> str:
    """Translate English text back to target_code language. No-op if English."""
    if target_code == "en":
        return text
    try:
        return GoogleTranslator(source="en", target=target_code).translate(text)
    except Exception:
        return text  # fall back to English if translation fails
