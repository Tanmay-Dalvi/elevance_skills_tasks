# Task 6: Multilingual Chatbot

A chatbot capable of communicating in multiple languages by automatically detecting the user's language, translating the input to English for processing, and translating the response back.

## Features
- **Automatic Language Detection:** Uses `langdetect` to identify the input language.
- **Seamless Translation:** Uses `deep-translator` to handle two-way translation behind the scenes.
- **Streamlit UI:** Displays the detected language flag and original/translated messages.

## How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Set your `GEMINI_API_KEY` in the `.env` file.
3. Start the application:
   ```bash
   streamlit run app.py
   ```
