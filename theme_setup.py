import streamlit as st

def apply_modern_theme():
    """
    Applies a Premium Dark theme to the Streamlit app.
    Features: Slate/Indigo palette, rounded corners, modern typography.
    """
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');

        /* Main app container */
        .stApp {
            font-family: 'Inter', sans-serif;
            background-color: #0f172a;
            color: #f8fafc;
        }

        /* Metric styling */
        div[data-testid="stMetric"] {
            background-color: #1e293b !important;
            border: 1px solid #334155 !important;
            padding: 1.5rem !important;
            border-radius: 16px !important;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -2px rgba(0, 0, 0, 0.1) !important;
        }
        
        div[data-testid="stMetricValue"] > div {
            font-size: 2.2rem !important;
            font-weight: 700 !important;
            color: #f8fafc !important;
        }

        div[data-testid="stMetricLabel"] > label {
            font-size: 0.85rem !important;
            font-weight: 600 !important;
            color: #94a3b8 !important;
            text-transform: uppercase !important;
            letter-spacing: 0.05em !important;
        }

        /* Sidebar styling */
        [data-testid="stSidebar"] {
            background-color: #0b0e14 !important;
            border-right: 1px solid #1e293b !important;
        }

        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
            color: #94a3b8 !important;
        }
        
        [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {
            color: #f1f5f9 !important;
        }

        /* Button styling */
        .stButton>button {
            width: 100%;
            border-radius: 10px !important;
            border: 1px solid #4f46e5 !important;
            padding: 0.5rem 1rem !important;
            background-color: #6366f1 !important;
            color: white !important;
            font-weight: 600 !important;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        }

        .stButton>button:hover {
            background-color: #4f46e5 !important;
            box-shadow: 0 0 20px rgba(99, 102, 241, 0.4) !important;
            transform: translateY(-2px) !important;
            border-color: #818cf8 !important;
        }

        /* Chat styling */
        [data-testid="stChatMessage"] {
            background-color: #1e293b !important;
            border: 1px solid #334155 !important;
            border-radius: 16px !important;
            margin-bottom: 1rem !important;
            padding: 1rem !important;
        }

        /* Input styling */
        .stTextInput>div>div>input, .stTextArea>div>div>textarea {
            background-color: #0b0e14 !important;
            color: #f8fafc !important;
            border-radius: 10px !important;
            border: 1px solid #334155 !important;
        }
        
        .stTextInput>div>div>input:focus, .stTextArea>div>div>textarea:focus {
            border-color: #6366f1 !important;
            box-shadow: 0 0 0 2px rgba(99, 102, 241, 0.2) !important;
        }

        /* Typography */
        h1 {
            color: #f8fafc !important;
            font-weight: 800 !important;
            letter-spacing: -0.025em !important;
        }

        h2, h3 {
            color: #e2e8f0 !important;
            font-weight: 700 !important;
        }

        /* Dividers */
        hr {
            border-color: #334155 !important;
            margin: 2rem 0 !important;
        }

        /* Tooltip and popover colors */
        div[data-testid="stTooltipContent"] {
            background-color: #1e293b !important;
            color: #f8fafc !important;
        }

        /* Medical Highlight Styling */
        .highlight-symptom {
            background-color: rgba(234, 179, 8, 0.2) !important;
            color: #fbbf24 !important;
            padding: 0 4px !important;
            border-radius: 4px !important;
            font-weight: 600 !important;
            border-bottom: 1px solid #eab308 !important;
        }
        .highlight-disease {
            background-color: rgba(59, 130, 246, 0.2) !important;
            color: #60a5fa !important;
            padding: 0 4px !important;
            border-radius: 4px !important;
            font-weight: 600 !important;
            border-bottom: 1px solid #3b82f6 !important;
        }
        .highlight-treatment {
            background-color: rgba(34, 197, 94, 0.2) !important;
            color: #4ade80 !important;
            padding: 0 4px !important;
            border-radius: 4px !important;
            font-weight: 600 !important;
            border-bottom: 1px solid #22c55e !important;
        }
        
        .qa-box {
            background-color: #1e293b !important;
            border: 1px solid #334155 !important;
            padding: 1.5rem !important;
            border-radius: 12px !important;
            color: #e2e8f0 !important;
            line-height: 1.6 !important;
            margin-top: 1rem !important;
            border-left: 4px solid #6366f1 !important;
        }

        .main-header {
            text-align: center !important;
            padding: 2rem 0 !important;
        }
        .main-header p {
            color: #94a3b8 !important;
            font-size: 1.1rem !important;
        }

        /* Chat Bubble Styling */
        .bubble-user {
            background-color: #6366f1 !important;
            color: white !important;
            padding: 0.8rem 1.2rem !important;
            border-radius: 18px 18px 4px 18px !important;
            margin: 0.5rem 0 0.5rem auto !important;
            max-width: 80% !important;
            box-shadow: 0 4px 12px rgba(99, 102, 241, 0.2) !important;
            word-wrap: break-word !important;
            display: block !important;
            width: fit-content !important;
        }

        .bubble-bot {
            background-color: #1e293b !important;
            border: 1px solid #334155 !important;
            color: #f8fafc !important;
            padding: 0.8rem 1.2rem !important;
            border-radius: 18px 18px 18px 4px !important;
            margin: 0.5rem auto 0.5rem 0 !important;
            max-width: 80% !important;
            word-wrap: break-word !important;
            display: block !important;
            width: fit-content !important;
        }

        .sentiment-badge {
            display: inline-block !important;
            padding: 0.2rem 0.6rem !important;
            border-radius: 999px !important;
            font-size: 0.75rem !important;
            font-weight: 600 !important;
            margin-top: 0.2rem !important;
        }

        .polarity-text {
            color: #64748b !important;
            font-size: 0.7rem !important;
            margin-bottom: 0.8rem !important;
            text-align: right !important;
        }

        /* Form / Input Container Styling */
        [data-testid="stForm"] {
            background-color: #0b0e14 !important;
            border: 1px solid #1e293b !important;
            border-radius: 16px !important;
            padding: 1.5rem !important;
            margin-top: 2rem !important;
        }

        /* Hide Streamlit elements */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}

        /* Custom scrollbar */
        ::-webkit-scrollbar {
            width: 8px;
            height: 8px;
        }
        ::-webkit-scrollbar-track {
            background: #0f172a;
        }
        ::-webkit-scrollbar-thumb {
            background: #334155;
            border-radius: 10px;
        }
        ::-webkit-scrollbar-thumb:hover {
            background: #475569;
        }
        </style>
    """, unsafe_allow_html=True)
