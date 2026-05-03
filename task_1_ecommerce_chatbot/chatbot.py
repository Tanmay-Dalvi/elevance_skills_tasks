from google import genai
from vector_store import search_vector_store
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Configure the Gemini API using the new google-genai SDK
# Using os.getenv for security as requested by user update
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# Use the latest gemini-2.5-flash model
MODEL_NAME = 'gemini-2.5-flash'

def get_chatbot_response(query, index, texts_list):
    """
    Retrieve context from vector store and generate response using Gemini.
    """
    # 1. Retrieve relevant info from FAISS
    context_chunks = search_vector_store(index, texts_list, query)
    context = "\n".join(context_chunks)
    
    # 2. Build the friendly, conversational system prompt
    # Strict instruction: Answer ONLY using provided context
    prompt = f"""
    You are a professional Customer Support Assistant for an e-commerce website.
    Your goal is to provide accurate and direct answers to customer queries.
    
    CRITICAL RULES:
    1. Answer ONLY using the information provided in the Context below.
    2. If the answer is not in the context, say exactly: “I’m sorry, I don’t have that information right now.”
    3. Do NOT make up any information or use your general knowledge to answer specific policy questions.
    4. Provide helpful but direct answers. Avoid excessive conversational filler or robotic phrases.
    
    Context:
    {context}
    
    Customer Question: {query}
    
    Helpful Response:
    """
    
    # 3. Generate response using Gemini
    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )
        return response.text, context_chunks
    except Exception as e:
        return f"Error generating response: {str(e)}", []

def simulate_periodic_update(index, texts_list, file_path):
    """
    Simulate updating knowledge from a text file.
    Reloads all lines from the file that aren't already in the store.
    """
    try:
        if not os.path.exists(file_path):
            return index, texts_list, 0

        with open(file_path, 'r', encoding='utf-8') as f:
            lines = [line.strip() for line in f.readlines() if line.strip()]
            
        # Filter out lines already present to avoid duplicates
        new_lines = [line for line in lines if line not in texts_list]
        
        if new_lines:
            from vector_store import add_to_vector_store
            index, texts_list = add_to_vector_store(index, texts_list, new_lines)
            return index, texts_list, len(new_lines)
        return index, texts_list, 0
    except Exception as e:
        print(f"Update error: {e}")
        return index, texts_list, 0
