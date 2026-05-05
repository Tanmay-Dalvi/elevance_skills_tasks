import streamlit as st
import os
from vector_store import create_vector_store, add_to_vector_store
from chatbot import get_chatbot_response
from utils import load_initial_data, format_retrieved_context
from theme_setup import apply_modern_theme

# --- Page Configuration ---
st.set_page_config(
    page_title="E-commerce Customer Support AI",
    page_icon="🛍️",
    layout="wide"
)

# Apply Premium Theme
apply_modern_theme()

# --- Define initial data path ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "data", "sample.txt")

# --- Logic for loading and initializing ---
def initialize_kb():
    """Initializes or reloads the knowledge base from sample.txt"""
    initial_texts = load_initial_data(DATA_PATH)
    if initial_texts:
        index, texts = create_vector_store(initial_texts)
        st.session_state.vector_index = index
        st.session_state.texts_list = texts
        return f"Successfully loaded {len(initial_texts)} entries! ✅"
    
    # Initialize with empty if nothing found
    st.session_state.vector_index = None
    st.session_state.texts_list = []
    return "Warning: No entries found in sample.txt! ⚠️"

# --- Session State Management ---
if 'vector_index' not in st.session_state:
    # Initialize first
    st.session_state.vector_index = None
    st.session_state.texts_list = []
    # AUTO LOAD ON STARTUP
    with st.spinner("Initializing Knowledge Base..."):
        msg = initialize_kb()
        st.session_state.status_message = msg

if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []

# --- Header Section ---
st.title("🛍️ E-commerce Support Assistant")
st.markdown("""
Hello! I am your shop's AI assistant. I can help you with questions about orders, refunds, shipping, and more.
How can I help you today?
""")

# --- Sidebar: Knowledge Management ---
with st.sidebar:
    st.header("📊 Support Dashboard")
    
    st.info(st.session_state.get('status_message', "System ready."))
    
    st.metric("KB Size (Entries)", len(st.session_state.get('texts_list', [])))
    
    if st.button("🔄 Force Reload KB"):
        with st.spinner("Reloading..."):
            msg = initialize_kb()
            st.session_state.status_message = msg
            st.rerun()

    st.divider()
    
    st.subheader("➕ Add Policy/Knowledge")
    new_data = st.text_area("Add new policy text:", placeholder="e.g., We now offer 2-hour delivery in London.")
    
    if st.button("Update System Knowledge"):
        if new_data.strip():
            with st.spinner("Updating..."):
                new_lines = [line.strip() for line in new_data.split('\n') if line.strip()]
                
                # Update Vector Store in session state
                if st.session_state.vector_index is None:
                    st.session_state.vector_index, st.session_state.texts_list = create_vector_store(new_lines)
                else:
                    st.session_state.vector_index, st.session_state.texts_list = add_to_vector_store(
                        st.session_state.vector_index, 
                        st.session_state.texts_list, 
                        new_lines
                    )
                
                # PERSISTENT STORAGE: Append to sample.txt
                try:
                    with open(DATA_PATH, 'a', encoding='utf-8') as f:
                        for line in new_lines:
                            f.write(f"\n{line}")
                    st.success(f"Added and saved {len(new_lines)} news entries!")
                    st.session_state.status_message = f"KB updated and saved permanently. ✅"
                except Exception as e:
                    st.error(f"Error saving to file: {e}")
        else:
            st.warning("Please enter some text.")

# --- Main Section: Chat Interface ---
# chat_container = st.container(height=500)

# Display chat history
for chat in st.session_state.chat_history:
    with st.chat_message(chat["role"]):
        st.markdown(chat["content"])

# User Input
if prompt := st.chat_input("How can I help you with your order?"):
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Add to chat history
    st.session_state.chat_history.append({"role": "user", "content": prompt})
    
    # Generate bot response
    with st.chat_message("assistant"):
        if st.session_state.get('vector_index') is not None:
            with st.spinner("Assistant is typing..."):
                response_text, retrieved_chunks = get_chatbot_response(
                    prompt, 
                    st.session_state.vector_index, 
                    st.session_state.texts_list
                )
                st.markdown(response_text)
        else:
            st.error("Knowledge base not initialized.")
            response_text = "I'm sorry, my knowledge base seems to be empty. Please contact the administrator."
            st.markdown(response_text)
            
    # Add assistant response to history
    st.session_state.chat_history.append({"role": "assistant", "content": response_text})

# --- Footer ---
st.divider()
st.caption("E-commerce Professional Support System")
