# Task 5: Sentiment Chatbot

An emotionally-intelligent chatbot that detects the user's sentiment and adapts its tone accordingly to provide a more empathetic and engaging experience.

## Features
- **Sentiment Detection:** Uses TextBlob to classify messages as positive, negative, or neutral.
- **Adaptive Tone:** Modifies the Gemini API prompt instructions based on the detected sentiment.
- **Streamlit UI:** Features a dynamic UI with sentiment badges and sentiment-colored elements.

## How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Download the required NLTK corpora for TextBlob:
   ```bash
   python -m textblob.download_corpora
   ```
3. Set your `GEMINI_API_KEY` in the `.env` file.
4. Start the application:
   ```bash
   streamlit run app.py
   ```
