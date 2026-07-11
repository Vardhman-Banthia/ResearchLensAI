import streamlit as st
from utils.export_utils import ExportData, export_to_pdf, export_to_docx, export_to_txt
from backend.database import PaperDatabase
from utils.constants import (
    SK_SUMMARY, SK_KEYWORDS_KEYBERT, SK_ANALYTICS, 
    SK_FILENAME, SK_PROCESSING_DONE, SK_PAGE_COUNT
)

def render_export_page():
    st.markdown("<h1 class='gradient-text'>Export Results</h1>", unsafe_allow_html=True)
    
    if not st.session_state.get(SK_PROCESSING_DONE):
        st.warning("Please upload and process a document first.")
        return
        
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown("<h3>Export Options</h3>", unsafe_allow_html=True)
        include_summary = st.checkbox("Include Summary", value=True)
        include_keywords = st.checkbox("Include Keywords", value=True)
        include_analytics = st.checkbox("Include Analytics", value=True)
        
        export_format = st.selectbox("Select Format", ["PDF", "DOCX", "TXT"])
        
    with col2:
        st.markdown("<h3>Preview & Download</h3>", unsafe_allow_html=True)
        
        if st.button("Prepare Export File", type="primary"):
            summary_short = st.session_state.get(SK_SUMMARY, {}).get('short', '')
            summary_medium = st.session_state.get(SK_SUMMARY, {}).get('medium', '')
            summary_detailed = st.session_state.get(SK_SUMMARY, {}).get('detailed', '')
            
            data = ExportData(
                filename=st.session_state.get(SK_FILENAME, "Unknown"),
                summary_short=summary_short,
                summary_medium=summary_medium,
                summary_detailed=summary_detailed,
                keywords=st.session_state.get(SK_KEYWORDS_KEYBERT, []),
                analytics=st.session_state.get(SK_ANALYTICS, {}),
                include_summary=include_summary,
                include_keywords=include_keywords,
                include_analytics=include_analytics
            )
            
            with st.spinner(f"Generating {export_format}..."):
                if export_format == "PDF":
                    buffer = export_to_pdf(data)
                    mime = "application/pdf"
                    ext = "pdf"
                elif export_format == "DOCX":
                    buffer = export_to_docx(data)
                    mime = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                    ext = "docx"
                else:
                    buffer = export_to_txt(data)
                    mime = "text/plain"
                    ext = "txt"
                    
                st.download_button(
                    label=f"📥 Download {export_format}",
                    data=buffer,
                    file_name=f"ResearchLens_Report.{ext}",
                    mime=mime
                )
                
            # Also save to DB history
            db = PaperDatabase()
            db.save_paper(
                filename=st.session_state[SK_FILENAME],
                page_count=st.session_state.get(SK_PAGE_COUNT, 0),
                word_count=st.session_state.get(SK_ANALYTICS, {}).get('word_count', 0),
                summary_short=summary_short,
                summary_medium=summary_medium,
                summary_detailed=summary_detailed,
                keywords={'keybert': st.session_state.get(SK_KEYWORDS_KEYBERT, [])},
                analytics=st.session_state.get(SK_ANALYTICS, {})
            )
            st.success("Results saved to history.")
            
    st.markdown("<hr>", unsafe_allow_html=True)
    st.markdown("<h3>Recent Uploads</h3>", unsafe_allow_html=True)
    
    db = PaperDatabase()
    history = db.get_history(limit=5)
    
    if history:
        for item in history:
            st.markdown(f"""
            <div class='glass-card' style='padding: 15px; margin-bottom: 10px;'>
                <div style='display: flex; justify-content: space-between;'>
                    <strong>{item['filename']}</strong>
                    <span style='color: #A0A4B0;'>{item['upload_date']}</span>
                </div>
                <div style='color: #6B7080; font-size: 0.9rem; margin-top: 5px;'>
                    Pages: {item['page_count']} | Words: {item['word_count']}
                </div>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.write("No history available yet.")
