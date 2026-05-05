import streamlit as st
from google import genai
from PIL import Image
import os
import time
from dotenv import load_dotenv

# --- CONFIGURATION ---
load_dotenv()
if not os.getenv("GEMINI_API_KEY"):
    load_dotenv("../.env")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    GEMINI_API_KEY = "PASTE_YOUR_API_KEY_HERE"

# Initialize the Gemini Client
client = genai.Client(api_key=GEMINI_API_KEY)

# --- MODEL SELECTION ---
model_name = "gemini-2.5-flash"

# --- RETRY HELPER ---
def generate_with_retry(contents, max_retries=4, delay=4):
    """Calls the Gemini API with automatic retry logic for 503 errors."""
    for attempt in range(max_retries):
        try:
            response = client.models.generate_content(
                model=model_name,
                contents=contents
            )
            return response.text
        except Exception as e:
            err_str = str(e)
            if "503" in err_str or "UNAVAILABLE" in err_str:
                if attempt < max_retries - 1:
                    time.sleep(delay)  # Wait before retrying
                    continue
            # For non-503 errors or final attempt, raise
            raise e
    raise Exception("Model unavailable after multiple retries. Please try again in a minute.")

# --- UI SETUP ---
st.set_page_config(page_title="Gemini Multimodal Chatbot", layout="wide", page_icon="🤖")

from theme_setup import apply_modern_theme
apply_modern_theme()

st.title("🤖 Multimodal AI Chatbot")
st.write("Welcome! I can chat with you and also 'see' images. Upload an image or just type a message below.")

# Check for API key warning
if GEMINI_API_KEY == "PASTE_YOUR_API_KEY_HERE":
    st.warning("⚠️ No GEMINI_API_KEY found. Please add it to your .env file or paste it in the code.")

# --- SIDEBAR (Image Upload) ---
with st.sidebar:
    st.header("Upload Settings")
    uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])
    
    if uploaded_file:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Image", use_container_width=True)
        st.success("Image uploaded successfully!")
    else:
        st.info("Upload an image to start multimodal chat.")

# --- CHAT INTERFACE ---
user_prompt = st.chat_input("Ask me anything about the image or just say hi...")

if user_prompt:
    with st.spinner(f"Generating response (auto-retry enabled)..."):
        try:
            if uploaded_file:
                # Scenario: Image + Text
                result = generate_with_retry([user_prompt, image])
                st.subheader("Analysis & Answer")
                st.write(result)
            else:
                # Scenario: Text Only
                result = generate_with_retry(user_prompt)
                st.subheader("Response")
                st.write(result)

        except Exception as e:
            err_str = str(e)
            if "503" in err_str or "UNAVAILABLE" in err_str:
                st.error("⏳ The Gemini API is currently overloaded. Please wait 30 seconds and try again.")
            elif "API Key" in err_str or "API_KEY" in err_str:
                st.error("🔑 API Key error. Please check your .env file.")
            else:
                st.error(f"An error occurred: {e}")

# --- FOOTER ---
st.divider()
