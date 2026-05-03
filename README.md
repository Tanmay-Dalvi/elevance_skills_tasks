# Elevance Skills Tasks - Internship Project

This repository contains a collection of AI and chatbot tasks developed during the Elevance Skills internship. Each task demonstrates different natural language processing (NLP) capabilities, ranging from Retrieval-Augmented Generation (RAG) to multimodal processing, sentiment analysis, and multilingual support.

## Project Structure

The repository is organized into the following independent tasks:

- **`task_1_ecommerce_chatbot`**: A knowledge-based customer support assistant that answers questions directly based on provided data context.
- **`task_2_multimodal_chatbot`**: A chatbot that accepts both text and images, allowing users to ask context-specific questions about images.
- **`task_3_medical_qa_chatbot`**: A specialized AI chatbot grounded in medical datasets to answer health-related queries using a RAG pipeline.
- **`task_4_arxiv_chatbot`**: An expert-level chatbot designed to retrieve and simplify complex research papers from arXiv.
- **`task_5_sentiment_chatbot`**: An emotionally-intelligent chatbot that detects user sentiment (positive, negative, neutral) and adapts its response tone accordingly.
- **`task_6_multilingual_chatbot`**: A robust multilingual bot that auto-detects the user's language, processes it in English, and replies back in the user's native language.

## Getting Started

Each task is self-contained with its own `app.py` Streamlit entry point and `requirements.txt` file.

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Tanmay-Dalvi/elevance_skills_tasks.git
   cd elevance_skills_tasks
   ```

2. **Environment Variables:**
   A `.example_env` file is provided in the root directory. Rename it to `.env` or create a new `.env` file and add your Gemini API Key:
   ```env
   GEMINI_API_KEY="your_api_key_here"
   ```
   *(Note: Never push your `.env` file to version control. It is ignored via `.gitignore`.)*

3. **Running a Task:**
   Navigate into the desired task folder, install its dependencies, and run the Streamlit app. For example:
   ```bash
   cd task_5_sentiment_chatbot
   pip install -r requirements.txt
   streamlit run app.py
   ```

## Technologies Used
- **Python 3**
- **Streamlit** for interactive web UIs
- **Google Gemini API** (`google-genai` SDK) for LLM generation and multimodal tasks
- **FAISS & sentence-transformers** for vector search and RAG
- **TextBlob** for sentiment analysis
- **langdetect & deep-translator** for robust language detection and translation
