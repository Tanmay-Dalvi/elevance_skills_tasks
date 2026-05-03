import streamlit as st
import os

from utils import load_papers, get_api_key, search_papers_by_keyword
from vector_store import VectorStore
from chatbot import ExpertChatbot

st.set_page_config(page_title="Expert arXiv Chatbot", layout="wide", page_icon="🎓")

# --- Custom CSS for clean UI ---
st.markdown("""
<style>
    .paper-box {
        background-color: #f8f9fa;
        border-left: 4px solid #4a90e2;
        padding: 15px;
        margin-bottom: 10px;
        border-radius: 5px;
    }
    .dark-mode .paper-box {
        background-color: #212529;
        border-left: 4px solid #4a90e2;
    }
    div.stButton > button:first-child {
        width: 100%;
        border-radius: 6px;
    }
</style>
""", unsafe_allow_html=True)

# --- Initialization ---
@st.cache_resource
def load_resources():
    papers_path = os.path.join(os.path.dirname(__file__), "data", "papers.json")
    papers = load_papers(papers_path)
    vs = VectorStore(papers)
    return papers, vs

papers, vector_store = load_resources()

api_key = get_api_key()
if not api_key:
    st.error("GEMINI_API_KEY not found in .env file! Please add it to your root .env file to run the chatbot.")
    st.stop()

if 'chatbot' not in st.session_state:
    st.session_state.chatbot = ExpertChatbot(api_key=api_key)

# Manage state for summary displaying
if 'summary_result' not in st.session_state:
    st.session_state.summary_result = None

# --- UI Layout ---

st.title("🎓 Expert CS Research Assistant")
st.markdown("Ask complex questions about Computer Science research, and get simple, clear explanations.")

# Sidebar: Keyword search and summarize
with st.sidebar:
    st.header("📚 Explore Papers")
    st.write("Search the dataset by keyword or explore concepts.")
    
    keyword = st.text_input("Enter a keyword (e.g., 'Attention', 'Graph', 'System')")
    
    if keyword:
        matches = search_papers_by_keyword(papers, keyword)
        if matches:
            st.success(f"Found {len(matches)} matching papers.")
            for p in matches:
                with st.expander(p['title']):
                    st.caption(f"Category: {p['category']}")
                    st.write(f"**Abstract:** {p['abstract'][:200]}...")
                    if st.button("Summarize Paper", key=f"sum_{p['title']}"):
                        with st.spinner("Generating expert summary..."):
                            summary = st.session_state.chatbot.summarize_paper(p)
                            st.session_state.summary_result = {"title": p['title'], "content": summary}
        else:
            st.warning("No papers found matching that keyword.")

# Main area: summarize display and Q&A

# If the user clicks 'Summarize Paper', display it prominently
if st.session_state.summary_result:
    st.markdown("### 📝 Paper Summary")
    st.info(f"**{st.session_state.summary_result['title']}**\n\n{st.session_state.summary_result['content']}")
    if st.button("Close Summary"):
        st.session_state.summary_result = None
        st.rerun()

st.markdown("---")
st.subheader("💬 Ask the Expert")

# Chat history tracking
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if "context" in msg:
            with st.expander("📚 Related Papers (Context Used)"):
                for title in msg["context"]:
                    st.markdown(f"- *{title}*")

# Ask a question
user_query = st.chat_input("E.g., What is the attention mechanism in Transformers?")
if user_query:
    st.session_state.messages.append({"role": "user", "content": user_query})
    with st.chat_message("user"):
        st.markdown(user_query)
        
    with st.chat_message("assistant"):
        with st.spinner("Searching papers and formulating answer..."):
            retrieved = vector_store.search(user_query, top_k=3)
            titles = [p['title'] for p in retrieved]
            
            response = st.session_state.chatbot.answer_question(user_query, retrieved)
            st.markdown(response)
            
            with st.expander("📚 Related Papers (Context Used)"):
                for t in titles:
                    st.markdown(f"- *{t}*")
            
        st.session_state.messages.append({"role": "assistant", "content": response, "context": titles})
