import streamlit as st
from backend.analytics_engine import compute_document_analytics
from utils.visualization import (
    create_frequency_chart, create_word_cloud, 
    create_sentence_length_chart, create_keyword_comparison_chart
)
from utils.constants import (
    SK_RAW_TEXT, SK_PROCESSING_DONE, SK_ANALYTICS, 
    SK_KEYWORDS_KEYBERT, SK_KEYWORDS_TFIDF
)

def render_analytics_page():
    st.markdown("<h1 class='gradient-text'>Document Analytics</h1>", unsafe_allow_html=True)
    
    if not st.session_state.get(SK_PROCESSING_DONE):
        st.warning("Please upload and process a document first.")
        return
        
    if not st.session_state.get(SK_ANALYTICS):
        with st.spinner("Computing analytics..."):
            st.session_state[SK_ANALYTICS] = compute_document_analytics(st.session_state[SK_RAW_TEXT])
            
    stats = st.session_state[SK_ANALYTICS]
    
    st.markdown(f"""
    <div style='display: flex; gap: 15px; margin-bottom: 30px; flex-wrap: wrap;'>
        <div class='metric-card' style='flex: 1; min-width: 150px;'>
            <div class='metric-title'>Words</div>
            <div class='metric-value'>{stats['word_count']}</div>
        </div>
        <div class='metric-card' style='flex: 1; min-width: 150px;'>
            <div class='metric-title'>Sentences</div>
            <div class='metric-value'>{stats['sentence_count']}</div>
        </div>
        <div class='metric-card' style='flex: 1; min-width: 150px;'>
            <div class='metric-title'>Paragraphs</div>
            <div class='metric-value'>{stats['paragraph_count']}</div>
        </div>
        <div class='metric-card' style='flex: 1; min-width: 150px;'>
            <div class='metric-title'>Reading Time</div>
            <div class='metric-value'>{stats['reading_time_minutes']} min</div>
        </div>
        <div class='metric-card' style='flex: 1; min-width: 150px;'>
            <div class='metric-title'>Vocabulary</div>
            <div class='metric-value'>{stats['vocabulary_size']}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("<h3>Top Terms</h3>", unsafe_allow_html=True)
        fig_freq = create_frequency_chart(stats['most_frequent_terms'][:15])
        st.plotly_chart(fig_freq, use_container_width=True)
        
        st.markdown("<h3>Sentence Length Distribution</h3>", unsafe_allow_html=True)
        fig_len = create_sentence_length_chart(stats['sentence_lengths'])
        st.plotly_chart(fig_len, use_container_width=True)
        
    with col2:
        st.markdown("<h3>Word Cloud</h3>", unsafe_allow_html=True)
        word_freq = dict(stats['most_frequent_terms'])
        fig_wc = create_word_cloud(word_freq)
        st.pyplot(fig_wc)
        
        if st.session_state.get(SK_KEYWORDS_KEYBERT) and st.session_state.get(SK_KEYWORDS_TFIDF):
            st.markdown("<h3>Keyword Comparison</h3>", unsafe_allow_html=True)
            fig_kw = create_keyword_comparison_chart(
                st.session_state[SK_KEYWORDS_KEYBERT],
                st.session_state[SK_KEYWORDS_TFIDF]
            )
            st.plotly_chart(fig_kw, use_container_width=True)
