import streamlit as st
import json
import os
import re

# Set page config
st.set_page_config(
    page_title="Med-Q&A Chatbot",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded",
)

from theme_setup import apply_modern_theme
apply_modern_theme()

# Load Sample Dataset
@st.cache_data
def load_data():
    file_path = os.path.join(os.path.dirname(__file__), "medquad_sample.json")
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)

# Keyword overlap based similarity
def get_best_match(query, data):
    query_words = set(re.findall(r'\w+', query.lower()))
    best_score = -1
    best_item = None
    
    for item in data:
        question_words = set(re.findall(r'\w+', item["question"].lower()))
        # Score based on word overlap
        overlap = query_words.intersection(question_words)
        score = len(overlap) / len(query_words) if query_words else 0
        
        # Boost score if focus_area is in query
        if item["focus_area"].lower() in query.lower():
            score += 0.5
            
        if score > best_score:
            best_score = score
            best_item = item
            
    return best_item, best_score

# Entity Recognition and Highlighting
def highlight_entities(text):
    symptoms = ["fever", "headache", "pain", "nausea", "blind spots", "tired", "thirsty", "coughing", "wheezing", "fatigue", "memory loss"]
    diseases = ["glaucoma", "diabetes", "cancer", "hypertension", "asthma", "alzheimer's"]
    treatments = ["eye drops", "medications", "laser", "surgery", "insulin", "chemotherapy", "radiation therapy", "lifestyle changes"]
    
    # Apply highlighting for each category
    for s in symptoms:
        pattern = re.compile(rf'\b{re.escape(s)}\b', re.IGNORECASE)
        text = pattern.sub(f'<span class="highlight-symptom">{s}</span>', text)
    
    for d in diseases:
        pattern = re.compile(rf'\b{re.escape(d)}\b', re.IGNORECASE)
        text = pattern.sub(f'<span class="highlight-disease">{d}</span>', text)
        
    for t in treatments:
        pattern = re.compile(rf'\b{re.escape(t)}\b', re.IGNORECASE)
        text = pattern.sub(f'<span class="highlight-treatment">{t}</span>', text)
        
    return text

def main():
    st.title("🩺 Medical Q&A Chatbot")
    st.subheader("Reliable, Fast Medical Q&A for Interns")
    st.markdown("---")
    
    # Sidebar Info
    with st.sidebar:
        st.header("Medical Knowledge")
        st.info("I am trained on a sample of the **MedQuAD** dataset (NIH).")
        st.markdown("### Color Legend:")
        st.markdown('<p><span class="highlight-symptom">Symptoms</span> (Yellow)</p>', unsafe_allow_html=True)
        st.markdown('<p><span class="highlight-disease">Diseases</span> (Blue)</p>', unsafe_allow_html=True)
        st.markdown('<p><span class="highlight-treatment">Treatments</span> (Green)</p>', unsafe_allow_html=True)
        st.markdown("---")
        st.caption("Disclaimer: This is for educational purposes and internship demo only.")
        
    # Load Data
    data = load_data()

    # Search Box
    user_query = st.text_input("Ask a medical question...", placeholder="e.g. Symptoms of Diabetes?")
    
    if user_query:
        item, score = get_best_match(user_query, data)
        
        if score > 0.2:  # Found a decent match
            st.markdown(f"### Found Information on **{item['focus_area']}**")
            
            # Highlight and display
            highlighted_answer = highlight_entities(item['answer'])
            
            st.markdown(f'<div class="qa-box">{highlighted_answer}</div>', unsafe_allow_html=True)
            
            # Display source
            st.caption(f"Source: MedQuAD Dataset | Confidence Score: {min(score, 1.0):.2f}")
        else:
            st.warning("Sorry, I don't have detailed information on that yet. Try asking about symptoms, causes, or treatments for Glaucoma, Diabetes, Cancer, etc.")

    # Guided Examples
    st.markdown("---")
    st.subheader("Try clicking these:")
    examples = ["What is Glaucoma?", "Symptoms of Diabetes?", "How is Cancer treated?", "Asthma symptoms?"]
    cols = st.columns(4)
    for i, ex in enumerate(examples):
        if cols[i].button(ex):
            # Programmatically trigger search
            # (In true Streamlit, button sets a flag that we check)
            st.info(f"Copy this into the search box: **{ex}**")

if __name__ == "__main__":
    main()
