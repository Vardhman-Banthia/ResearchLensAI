import streamlit as st
from backend.summarizer import get_bart_summarizer, get_t5_summarizer
from backend.keyword_extractor import extract_keywords_keybert, extract_keywords_tfidf
from utils.constants import (
    SK_CLEANED_TEXT, SK_PROCESSING_DONE, SK_SUMMARY, 
    SK_KEYWORDS_KEYBERT, SK_KEYWORDS_TFIDF, SUMMARY_PRESETS, 
    BART_MODEL_NAME, T5_MODEL_NAME
)

def render_summary_page():
    st.markdown("<h1 class='gradient-text'>Summary & Keywords</h1>", unsafe_allow_html=True)
    
    if not st.session_state.get(SK_PROCESSING_DONE):
        st.warning("Please upload and process a document first.")
        return
        
    text_to_process = st.session_state[SK_CLEANED_TEXT]
    
    col1, col2 = st.columns(2)
    with col1:
        model_choice = st.selectbox("Select Summarization Model", ["BART (High Quality)", "T5 (Fast)"])
    with col2:
        length_choice = st.radio("Summary Length", list(SUMMARY_PRESETS.keys()), horizontal=True)
        
    if st.button("Generate Summary", type="primary"):
        with st.spinner("Generating summary... this may take a minute on CPU."):
            preset = SUMMARY_PRESETS[length_choice]
            
            if "BART" in model_choice:
                summarizer = get_bart_summarizer()
            else:
                summarizer = get_t5_summarizer()
                
            summary = summarizer.summarize(
                text_to_process, 
                max_length=preset['max_length'], 
                min_length=preset['min_length']
            )
            
            if SK_SUMMARY not in st.session_state or st.session_state[SK_SUMMARY] is None:
                st.session_state[SK_SUMMARY] = {}
                
            st.session_state[SK_SUMMARY][preset['label']] = summary
            
    if st.session_state.get(SK_SUMMARY) and SUMMARY_PRESETS[length_choice]['label'] in st.session_state[SK_SUMMARY]:
        st.markdown(f"""
        <div class="glass-card">
            <h3>Generated Summary ({length_choice})</h3>
            <p style="color: #FAFAFA; font-size: 1.1rem; line-height: 1.6;">
                {st.session_state[SK_SUMMARY][SUMMARY_PRESETS[length_choice]['label']]}
            </p>
        </div>
        """, unsafe_allow_html=True)
        
    st.markdown("<hr>", unsafe_allow_html=True)
    st.markdown("<h3>Keywords Extraction</h3>", unsafe_allow_html=True)
    
    kw_count = st.select_slider("Number of Keywords", options=[5, 10, 20], value=10)
    
    if not st.session_state.get(SK_KEYWORDS_KEYBERT):
        with st.spinner("Extracting keywords..."):
            st.session_state[SK_KEYWORDS_KEYBERT] = extract_keywords_keybert(text_to_process, top_n=20)
            st.session_state[SK_KEYWORDS_TFIDF] = extract_keywords_tfidf(text_to_process, top_n=20)
            
    tab1, tab2 = st.tabs(["KeyBERT (Semantic)", "TF-IDF (Statistical)"])
    
    with tab1:
        st.write("Keywords extracted using BERT embeddings based on semantic similarity.")
        kws = st.session_state[SK_KEYWORDS_KEYBERT][:kw_count]
        html = ""
        for kw in kws:
            html += f"<span class='keyword-badge'>{kw['keyword']} <span class='badge-score'>{kw['score']:.2f}</span></span>"
        st.markdown(html, unsafe_allow_html=True)
        
    with tab2:
        st.write("Keywords extracted using Term Frequency-Inverse Document Frequency.")
        kws = st.session_state[SK_KEYWORDS_TFIDF][:kw_count]
        html = ""
        for kw in kws:
            html += f"<span class='keyword-badge'>{kw['keyword']} <span class='badge-score'>{kw['score']:.2f}</span></span>"
        st.markdown(html, unsafe_allow_html=True)
