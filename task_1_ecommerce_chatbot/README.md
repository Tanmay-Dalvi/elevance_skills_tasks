# Task 1: E-commerce Customer Support AI

A knowledge-based chatbot designed to provide direct and accurate answers to customer queries based on predefined policies, without making up facts.

## Features
- **Retrieval-Augmented Generation (RAG):** Uses FAISS and sentence-transformers to retrieve relevant knowledge.
- **Gemini AI Integration:** Generates responses based strictly on the retrieved context.
- **Streamlit UI:** Simple and interactive web interface.

## How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Create a `.env` file in the root directory and add your `GEMINI_API_KEY`.
3. Start the application:
   ```bash
   streamlit run app.py
   ```
