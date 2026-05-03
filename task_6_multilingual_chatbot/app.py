"""
app.py
Streamlit UI for the Multilingual Chatbot (Task 6).
"""

# pylint: disable=invalid-name

import os
import streamlit as st  # type: ignore
from dotenv import load_dotenv  # type: ignore

from language_utils import (  # type: ignore
    detect_language,
    translate_to_english,
    translate_from_english,
)
from chatbot import MultilingualChatbot  # type: ignore

# ── Environment ───────────────────────────────────────────────────────────────
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), "..", ".env"))
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "PASTE_YOUR_API_KEY_HERE")

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Multilingual Chatbot",
    page_icon="🌍",
    layout="centered",
)

# ── CSS ───────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

.stApp {
    background: linear-gradient(135deg, #0a1628, #0d2137, #0a2744);
    min-height: 100vh;
}

/* Extra bottom padding so chat isn't hidden behind fixed bar */
.main .block-container {
    padding-bottom: 170px !important;
    max-width: 820px !important;
}

/* ── Header ── */
.header {
    text-align: center;
    padding: 2.2rem 0 0.6rem;
}
.header h1 {
    font-size: 2.3rem;
    font-weight: 700;
    background: linear-gradient(90deg, #38bdf8, #818cf8, #34d399);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 0 0 0.3rem;
}
.header p {
    color: #64748b;
    font-size: 0.95rem;
    margin: 0;
}

/* ── Supported languages pill row ── */
.lang-pills {
    display: flex;
    flex-wrap: wrap;
    gap: 0.4rem;
    justify-content: center;
    margin: 0.8rem 0 1.4rem;
}
.lang-pill {
    background: rgba(56,189,248,0.1);
    border: 1px solid rgba(56,189,248,0.25);
    color: #38bdf8;
    border-radius: 999px;
    padding: 0.22rem 0.7rem;
    font-size: 0.78rem;
    font-weight: 500;
}

/* ── Chat bubbles ── */
.bubble-user {
    background: linear-gradient(135deg, #0ea5e9, #6366f1);
    color: #fff;
    padding: 0.85rem 1.1rem;
    border-radius: 18px 18px 4px 18px;
    margin: 0.5rem 0 0.25rem auto;
    max-width: 78%;
    box-shadow: 0 4px 16px rgba(14,165,233,0.35);
    word-wrap: break-word;
}
.bubble-bot {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.1);
    color: #e2e8f0;
    padding: 0.85rem 1.1rem;
    border-radius: 18px 18px 18px 4px;
    margin: 0.25rem auto 0.1rem 0;
    max-width: 78%;
    word-wrap: break-word;
    backdrop-filter: blur(8px);
}

/* ── Language detection badge ── */
.lang-badge {
    display: inline-block;
    background: rgba(56,189,248,0.12);
    border: 1px solid rgba(56,189,248,0.3);
    color: #38bdf8;
    border-radius: 999px;
    padding: 0.22rem 0.7rem;
    font-size: 0.78rem;
    font-weight: 600;
    margin: 0.15rem 0 0.1rem 0;
}
.translated-note {
    color: #475569;
    font-size: 0.73rem;
    margin-bottom: 0.4rem;
    font-style: italic;
}

/* ── Fixed input bar ── */
section[data-testid="stForm"],
div[data-testid="stForm"] {
    position: fixed !important;
    bottom: 0 !important;
    left: 50% !important;
    transform: translateX(-50%) !important;
    width: min(720px, 92vw) !important;
    background: rgba(8, 18, 38, 0.97) !important;
    backdrop-filter: blur(16px) !important;
    -webkit-backdrop-filter: blur(16px) !important;
    border: 1px solid rgba(56,189,248,0.12) !important;
    border-bottom: none !important;
    border-radius: 16px 16px 0 0 !important;
    padding: 1rem 1.4rem 1.1rem !important;
    z-index: 99999 !important;
    margin: 0 !important;
}

/* Input field */
.stTextInput > div > div > input {
    background: rgba(255,255,255,0.06) !important;
    border: 1px solid rgba(56,189,248,0.2) !important;
    border-radius: 12px !important;
    color: #f1f5f9 !important;
    padding: 0.75rem 1rem !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.95rem !important;
}
.stTextInput > div > div > input:focus {
    border-color: #38bdf8 !important;
    box-shadow: 0 0 0 2px rgba(56,189,248,0.25) !important;
    outline: none !important;
}
.stTextInput > div > div > input::placeholder { color: #475569 !important; }

/* Buttons */
.stButton > button, .stFormSubmitButton > button {
    background: linear-gradient(135deg, #0ea5e9, #6366f1) !important;
    color: #fff !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 0.65rem 1.2rem !important;
    font-weight: 600 !important;
    font-size: 0.92rem !important;
    transition: opacity 0.2s, transform 0.15s !important;
    width: 100% !important;
}
.stButton > button:hover, .stFormSubmitButton > button:hover {
    opacity: 0.85 !important;
    transform: translateY(-1px) !important;
}

hr { border-color: rgba(255,255,255,0.06) !important; }
#MainMenu, footer { visibility: hidden; }
</style>
""", unsafe_allow_html=True)

# ── Session state ─────────────────────────────────────────────────────────────
if "chatbot" not in st.session_state:
    st.session_state["chatbot"] = MultilingualChatbot(api_key=GEMINI_API_KEY)
if "history" not in st.session_state:
    # Each item: {role, text, lang_info, translated_text}
    st.session_state["history"] = []

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="header">
    <h1>🌍 Multilingual Chatbot</h1>
    <p>Type in any language — I'll detect it and reply in the same language.</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="lang-pills">
    <span class="lang-pill">🇬🇧 English</span>
    <span class="lang-pill">🇮🇳 Hindi</span>
    <span class="lang-pill">🇮🇳 Marathi</span>
    <span class="lang-pill">🇪🇸 Spanish</span>
    <span class="lang-pill">🇫🇷 French</span>
    <span class="lang-pill">🇩🇪 German</span>
    <span class="lang-pill">🇯🇵 Japanese</span>
    <span class="lang-pill">🌐 + more</span>
</div>
""", unsafe_allow_html=True)

st.markdown("<hr>", unsafe_allow_html=True)

# ── Chat history ──────────────────────────────────────────────────────────────
for msg in st.session_state["history"]:
    if msg["role"] == "user":
        lang = msg.get("lang_info", {})
        badge = ""
        if lang:
            badge = (
                f'<div>'
                f'<span class="lang-badge">'
                f'{lang.get("flag","🌐")} {lang.get("name","Unknown")}'
                f'</span>'
                f'</div>'
            )
        # show original text in bubble
        st.markdown(
            f'<div class="bubble-user">{msg["text"]}</div>{badge}',
            unsafe_allow_html=True,
        )
        # show English translation note if message wasn't English
        if lang.get("code", "en") != "en" and msg.get("translated_text"):
            st.markdown(
                f'<div class="translated-note">🔄 English: "{msg["translated_text"]}"</div>',
                unsafe_allow_html=True,
            )
    else:
        lang = msg.get("lang_info", {})
        note = ""
        if lang and lang.get("code", "en") != "en":
            note = f'<div class="translated-note">💬 Responding in {lang.get("flag","🌐")} {lang.get("name","")}</div>'
        st.markdown(
            f'{note}<div class="bubble-bot">🤖 {msg["text"]}</div>',
            unsafe_allow_html=True,
        )

st.markdown("<hr>", unsafe_allow_html=True)

# ── Input form ────────────────────────────────────────────────────────────────
with st.form(key="chat_form", clear_on_submit=True):
    user_input = st.text_input(
        label="message",
        placeholder=(
            "Type in any language…  |  "
            "किसी भी भाषा में लिखें…  |  "
            "कोणत्याही भाषेत लिहा…"
        ),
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

    # 1. Detect language
    lang_info = detect_language(raw_text)

    # 2. Translate to English for processing
    english_text = translate_to_english(raw_text, lang_info["code"])

    # 3. Save user message
    st.session_state["history"].append({
        "role": "user",
        "text": raw_text,
        "lang_info": lang_info,
        "translated_text": english_text if lang_info["code"] != "en" else None,
    })

    # 4. Generate English response from Gemini
    with st.spinner(f"Thinking in {lang_info['flag']} {lang_info['name']}…"):
        english_response = st.session_state["chatbot"].generate_response(english_text)

    # 5. Translate response back to user's language
    final_response = translate_from_english(english_response, lang_info["code"])

    # 6. Save bot reply
    st.session_state["history"].append({
        "role": "bot",
        "text": final_response,
        "lang_info": lang_info,
    })

    st.rerun()
