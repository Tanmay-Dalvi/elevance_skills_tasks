"""
app.py
Streamlit UI for the Sentiment-Aware Chatbot (Task 5).
Uses st.form to avoid loop-detection errors from st.rerun().
"""

# pylint: disable=invalid-name

import os
import streamlit as st  # type: ignore
from dotenv import load_dotenv  # type: ignore

from sentiment import analyze_sentiment  # type: ignore
from chatbot import SentimentChatbot  # type: ignore

# ── Load environment ──────────────────────────────────────────────────────────
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), "..", ".env"))
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "PASTE_YOUR_API_KEY_HERE")

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Sentiment Chatbot",
    page_icon="🧠",
    layout="centered",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
        min-height: 100vh;
    }

    /* ── Push chat content above the fixed input bar ── */
    .main .block-container {
        padding-bottom: 160px !important;
        max-width: 860px !important;
    }

    /* ── Header ── */
    .main-header {
        text-align: center;
        padding: 2rem 0 1rem;
    }
    .main-header h1 {
        font-size: 2.4rem;
        font-weight: 700;
        background: linear-gradient(90deg, #a78bfa, #60a5fa, #34d399);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.2rem;
    }
    .main-header p {
        color: #94a3b8;
        font-size: 1rem;
    }

    /* ── Chat bubbles ── */
    .bubble-user {
        background: linear-gradient(135deg, #4f46e5, #7c3aed);
        color: #fff;
        padding: 0.85rem 1.1rem;
        border-radius: 18px 18px 4px 18px;
        margin: 0.5rem 0 0.2rem auto;
        max-width: 80%;
        box-shadow: 0 4px 14px rgba(79,70,229,0.4);
        word-wrap: break-word;
    }

    .bubble-bot {
        background: rgba(255,255,255,0.06);
        border: 1px solid rgba(255,255,255,0.12);
        color: #e2e8f0;
        padding: 0.85rem 1.1rem;
        border-radius: 18px 18px 18px 4px;
        margin: 0.2rem auto 0.5rem 0;
        max-width: 80%;
        word-wrap: break-word;
        backdrop-filter: blur(8px);
    }

    /* ── Sentiment badge ── */
    .sentiment-badge {
        display: inline-block;
        padding: 0.28rem 0.75rem;
        border-radius: 999px;
        font-size: 0.82rem;
        font-weight: 600;
        margin: 0.2rem 0 0.1rem 0;
    }

    .polarity-text {
        color: #94a3b8;
        font-size: 0.75rem;
        margin-bottom: 0.4rem;
    }

    /* ── Fixed input bar — centered, max 680px wide ── */
    section[data-testid="stForm"],
    div[data-testid="stForm"] {
        position: fixed !important;
        bottom: 0 !important;
        left: 50% !important;
        transform: translateX(-50%) !important;
        width: min(680px, 92vw) !important;
        background: rgba(10, 8, 30, 0.97) !important;
        backdrop-filter: blur(16px) !important;
        -webkit-backdrop-filter: blur(16px) !important;
        border: 1px solid rgba(255,255,255,0.09) !important;
        border-bottom: none !important;
        border-radius: 16px 16px 0 0 !important;
        padding: 1rem 1.4rem !important;
        z-index: 99999 !important;
        margin: 0 !important;
    }

    /* ── Input field ── */
    .stTextInput > div > div > input {
        background: rgba(255,255,255,0.07) !important;
        border: 1px solid rgba(255,255,255,0.15) !important;
        border-radius: 12px !important;
        color: #f1f5f9 !important;
        padding: 0.75rem 1rem !important;
        font-family: 'Inter', sans-serif !important;
        font-size: 0.95rem !important;
    }
    .stTextInput > div > div > input:focus {
        border-color: #7c3aed !important;
        box-shadow: 0 0 0 2px rgba(124,58,237,0.35) !important;
        outline: none !important;
    }
    .stTextInput > div > div > input::placeholder {
        color: #64748b !important;
    }

    /* ── Buttons ── */
    .stButton > button,
    .stFormSubmitButton > button {
        background: linear-gradient(135deg, #7c3aed, #4f46e5) !important;
        color: #fff !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 0.65rem 1.4rem !important;
        font-weight: 600 !important;
        font-size: 0.92rem !important;
        transition: opacity 0.2s, transform 0.15s !important;
        width: 100% !important;
    }
    .stButton > button:hover,
    .stFormSubmitButton > button:hover {
        opacity: 0.88 !important;
        transform: translateY(-1px) !important;
    }

    hr { border-color: rgba(255,255,255,0.08) !important; }

    /* Hide Streamlit branding */
    #MainMenu, footer { visibility: hidden; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ── Session state ─────────────────────────────────────────────────────────────
if (
    "chatbot" not in st.session_state
    or st.session_state.get("_model_id") != SentimentChatbot.MODEL_ID
):
    st.session_state["chatbot"] = SentimentChatbot(api_key=GEMINI_API_KEY)
    st.session_state["_model_id"] = SentimentChatbot.MODEL_ID

if "history" not in st.session_state:
    # Each item: {"role": "user"|"bot", "text": str, "sentiment": dict|None}
    st.session_state["history"] = []

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown(
    """
    <div class="main-header">
        <h1>🧠 Sentiment Chatbot</h1>
        <p>I detect how you feel and respond accordingly.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("<hr>", unsafe_allow_html=True)

# ── Chat history ──────────────────────────────────────────────────────────────
for msg in st.session_state["history"]:
    if msg["role"] == "user":
        sentiment = msg.get("sentiment")
        badge_html = ""
        if sentiment:
            badge_html = (
                f'<div>'
                f'<span class="sentiment-badge" '
                f'style="background:{sentiment["color"]}22; color:{sentiment["color"]}; '
                f'border:1px solid {sentiment["color"]}55;">'
                f'{sentiment["emoji"]} {sentiment["label"].capitalize()}'
                f'</span>'
                f'<div class="polarity-text">Polarity score: {sentiment["polarity"]}</div>'
                f'</div>'
            )
        st.markdown(
            f'<div class="bubble-user">{msg["text"]}</div>{badge_html}',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            f'<div class="bubble-bot">🤖 {msg["text"]}</div>',
            unsafe_allow_html=True,
        )

st.markdown("<hr>", unsafe_allow_html=True)

# ── Input form ────────────────────────────────────────────────────────────────
with st.form(key="chat_form", clear_on_submit=True):
    user_input = st.text_input(
        label="Your message",
        placeholder="Type your message here…",
        label_visibility="collapsed",
    )
    col_send, col_clear = st.columns([3, 1])
    with col_send:
        submitted = st.form_submit_button("Send ➤", use_container_width=True)
    with col_clear:
        clear = st.form_submit_button("🗑️ Clear", use_container_width=True)

# ── Handle clear ──────────────────────────────────────────────────────────────
if clear:
    st.session_state["history"] = []
    st.rerun()

# ── Handle send ───────────────────────────────────────────────────────────────
if submitted and user_input.strip():
    raw_text = user_input.strip()

    # 1. Detect sentiment
    sentiment = analyze_sentiment(raw_text)

    # 2. Store user message
    st.session_state["history"].append(
        {"role": "user", "text": raw_text, "sentiment": sentiment}
    )

    # 3. Generate bot response
    with st.spinner("Thinking…"):
        bot_reply = st.session_state["chatbot"].respond(raw_text, sentiment["label"])

    # 4. Store bot reply
    st.session_state["history"].append(
        {"role": "bot", "text": bot_reply, "sentiment": None}
    )

    st.rerun()
