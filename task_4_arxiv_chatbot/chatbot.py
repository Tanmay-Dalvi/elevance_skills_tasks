import time
from google import genai

class ExpertChatbot:
    def __init__(self, api_key):
        # Using the standard gemini client
        self.client = genai.Client(api_key=api_key)
        self.model_id = "gemini-2.5-flash"
        
        # Expert AI System Prompt as required
        self.system_prompt = """You are an Expert AI assistant explaining research papers in simple language.
Follow these instructions strictly:
- Explain clearly and accurately.
- Avoid jargon whenever possible. If you must use jargon, correctly explain it.
- Use simple real-world examples to illustrate complex concepts.
- If you don't have enough information to answer a question based on the provided context, clearly state: "I don't have enough information".
Base your answers primarily on the provided context."""

    def _generate_with_retry(self, contents, max_retries=3, initial_delay=2):
        """Helper to call Gemini API with exponential backoff retry for 503 errors."""
        for attempt in range(max_retries):
            try:
                response = self.client.models.generate_content(
                    model=self.model_id,
                    contents=contents
                )
                return response.text
            except Exception as e:
                error_msg = str(e).upper()
                # Check for 503 UNAVAILABLE or 429 RESOURCE_EXHAUSTED
                if ("503" in error_msg or "UNAVAILABLE" in error_msg or "DEMAND" in error_msg) and attempt < max_retries - 1:
                    delay = initial_delay * (2 ** attempt)
                    time.sleep(delay)
                    continue
                return f"Error communicating with Gemini API: {str(e)}"

    def answer_question(self, query, retrieved_papers):
        """Generates an answer based on user query and RAG context."""
        context = ""
        for i, paper in enumerate(retrieved_papers):
            context += f"\n--- Paper {i+1} ---\nTitle: {paper['title']}\nAbstract: {paper['abstract']}\n"
        
        prompt = f"{self.system_prompt}\n\nContext:\n{context}\n\nUser Question:\n{query}\n\nAnswer:"
        return self._generate_with_retry(contents=prompt)

    def summarize_paper(self, paper):
        """Generates a simple summary of a specific paper."""
        prompt = f"""{self.system_prompt}
Please summarize the following research paper abstract in very simple, easy-to-understand terms. Use an analogy if helpful. Explain the core idea without mathematics or complex terminology.

Title: {paper['title']}
Category: {paper['category']}
Abstract: {paper['abstract']}
Summary:"""
        return self._generate_with_retry(contents=prompt)
