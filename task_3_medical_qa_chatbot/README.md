# Task 3: Medical Q&A Chatbot

A specialized chatbot designed to answer medical-related questions using predefined medical datasets and the Gemini AI API.

## Features
- **Medical Context:** Grounded responses based on medical documents or datasets.
- **RAG Pipeline:** Utilizes vector search for accurate information retrieval.
- **Streamlit UI:** Clean interface optimized for Q&A interactions.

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
