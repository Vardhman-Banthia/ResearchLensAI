import streamlit as st
from backend.pdf_extractor import extract_text
from backend.preprocessor import preprocess_text
from utils.constants import (
    SK_UPLOADED_FILE, SK_FILE_BYTES, SK_FILENAME, SK_RAW_TEXT, 
    SK_CLEANED_TEXT, SK_PREPROCESS_STATS, SK_PAGE_COUNT, 
    SK_PROCESSING_DONE, MAX_FILE_SIZE_MB, COLORS, SK_PAGES, SK_CHAT_HISTORY, SK_RAG_VECTORSTORE
)

def render_upload_page():
    st.markdown("<h1 class='gradient-text'>Upload Research Paper</h1>", unsafe_allow_html=True)
    st.write("Upload a PDF document to begin the analysis pipeline.")
    
    uploaded_file = st.file_uploader("Choose a PDF file", type=['pdf'], key='pdf_uploader')
    
    if uploaded_file is not None:
        file_size_mb = uploaded_file.size / (1024 * 1024)
        if file_size_mb > MAX_FILE_SIZE_MB:
            st.error(f"File size ({file_size_mb:.1f} MB) exceeds maximum limit of {MAX_FILE_SIZE_MB} MB.")
            return
            
        if st.session_state.get(SK_FILENAME) != uploaded_file.name:
            file_bytes = uploaded_file.read()
            st.session_state[SK_FILE_BYTES] = file_bytes
            st.session_state[SK_FILENAME] = uploaded_file.name
            
            with st.spinner("Extracting text from PDF..."):
                try:
                    extraction_result = extract_text(file_bytes)
                    st.session_state[SK_RAW_TEXT] = extraction_result['text']
                    st.session_state[SK_PAGE_COUNT] = extraction_result['page_count']
                    st.session_state[SK_PAGES] = extraction_result.get('pages', [])
                    st.session_state[SK_PROCESSING_DONE] = False
                    # Clear old cache
                    for key in [SK_CLEANED_TEXT, 'summary', 'keywords_keybert', 'keywords_tfidf', 'analytics', SK_CHAT_HISTORY, SK_RAG_VECTORSTORE]:
                        if key in st.session_state:
                            st.session_state[key] = None
                except Exception as e:
                    st.error(f"Error during extraction: {e}")
                    return
                    
        st.success(f"✅ Loaded: {st.session_state[SK_FILENAME]} ({st.session_state[SK_PAGE_COUNT]} pages)")
        
        with st.expander("Preview Extracted Text"):
            preview = st.session_state[SK_RAW_TEXT][:1000] + "..." if len(st.session_state[SK_RAW_TEXT]) > 1000 else st.session_state[SK_RAW_TEXT]
            st.text(preview)
            
        if not st.session_state.get(SK_PROCESSING_DONE):
            if st.button("Process Document", type="primary"):
                with st.spinner("Preprocessing text (cleaning, tokenizing, lemmatizing)..."):
                    preprocessed = preprocess_text(st.session_state[SK_RAW_TEXT])
                    st.session_state[SK_CLEANED_TEXT] = preprocessed['cleaned_text']
                    st.session_state[SK_PREPROCESS_STATS] = preprocessed['stats']
                    st.session_state[SK_PROCESSING_DONE] = True
                    st.rerun()
        else:
            st.info("Document has been processed. Head to the Summary or Analytics pages.")
            stats = st.session_state[SK_PREPROCESS_STATS]
            st.markdown(f"""
            <div style='display: flex; gap: 20px; margin-top: 20px;'>
                <div class='metric-card' style='flex: 1;'>
                    <div class='metric-title'>Tokens</div>
                    <div class='metric-value'>{stats['token_count']}</div>
                </div>
                <div class='metric-card' style='flex: 1;'>
                    <div class='metric-title'>Unique Terms</div>
                    <div class='metric-value'>{stats['unique_tokens']}</div>
                </div>
                <div class='metric-card' style='flex: 1;'>
                    <div class='metric-title'>Stopwords Removed</div>
                    <div class='metric-value'>{stats['stopwords_removed']}</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
