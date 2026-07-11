import streamlit as st

def render_home_page():
    st.markdown('<div class="hero-title">ResearchLens AI</div>', unsafe_allow_html=True)
    st.markdown("""
    <p style='text-align: center; color: #A0A4B0; font-size: 1.2rem; margin-bottom: 3rem;'>
        AI-Powered Research Paper Summarization & Keyword Extraction System
    </p>
    """, unsafe_allow_html=True)
    
    st.markdown("<h2 class='gradient-text'>Features</h2>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="glass-card">
            <h3>📄 PDF Processing</h3>
            <p>Advanced text extraction from multi-column academic research papers.</p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("""
        <div class="glass-card">
            <h3>🔑 Keyword Extraction</h3>
            <p>Discover important terms using KeyBERT and TF-IDF analysis.</p>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown("""
        <div class="glass-card">
            <h3>🧹 Smart Preprocessing</h3>
            <p>Clean and normalize text using SpaCy and NLTK to remove noise.</p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("""
        <div class="glass-card">
            <h3>📊 Document Analytics</h3>
            <p>Get rich statistics and beautiful Plotly visualizations.</p>
        </div>
        """, unsafe_allow_html=True)
        
    with col3:
        st.markdown("""
        <div class="glass-card">
            <h3>📝 AI Summarization</h3>
            <p>Generate highly accurate summaries using BART and T5 Transformers.</p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("""
        <div class="glass-card">
            <h3>📥 Export Results</h3>
            <p>Download comprehensive reports in PDF, DOCX, or TXT formats.</p>
        </div>
        """, unsafe_allow_html=True)
        
    st.markdown("<hr>", unsafe_allow_html=True)
    st.markdown("<h2 class='gradient-text'>How It Works</h2>", unsafe_allow_html=True)
    
    st.markdown("""
    1. **Upload** your research paper (PDF).
    2. The system **extracts** and **preprocesses** the text automatically.
    3. Head to the **Summary** page to generate insights.
    4. View charts in **Analytics** and download reports in **Export**.
    """)
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown("<h4 style='text-align: center; color: #6B7080;'>Built with Streamlit, HuggingFace Transformers, SpaCy, and Plotly</h4>", unsafe_allow_html=True)
