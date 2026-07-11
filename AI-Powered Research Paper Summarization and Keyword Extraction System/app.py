import streamlit as st
from frontend.styles import inject_custom_css
from frontend.home import render_home_page
from frontend.upload import render_upload_page
from frontend.summary import render_summary_page
from frontend.analytics import render_analytics_page
from frontend.export import render_export_page
from frontend.assistant import render_assistant_page
from utils.constants import APP_NAME, APP_ICON, APP_VERSION, NAV_PAGES, SK_PROCESSING_DONE

st.set_page_config(page_title=APP_NAME, page_icon=APP_ICON, layout='wide', initial_sidebar_state='expanded')

inject_custom_css()

# Initialize session state keys
for key in ['uploaded_file', 'file_bytes', 'filename', 'raw_text', 'cleaned_text', 
            'preprocess_stats', 'summary', 'keywords_keybert', 'keywords_tfidf', 
            'analytics', 'page_count', 'processing_done', 'pages', 'chat_history', 'rag_vectorstore']:
    if key not in st.session_state:
        st.session_state[key] = None

with st.sidebar:
    st.markdown(f"<h2 class='gradient-text'>{APP_ICON} {APP_NAME}</h2>", unsafe_allow_html=True)
    st.markdown(f"<p style='color: #6B7080; font-size: 0.8rem;'>Version {APP_VERSION}</p>", unsafe_allow_html=True)
    st.markdown("<hr style='margin: 10px 0;'>", unsafe_allow_html=True)
    
    selected_page = st.radio("Navigation", list(NAV_PAGES.keys()), label_visibility="collapsed")
    
    st.markdown("<hr style='margin: 10px 0;'>", unsafe_allow_html=True)
    
    if st.session_state.get(SK_PROCESSING_DONE):
        st.markdown("🟢 **Document Loaded**")
        st.markdown(f"<p style='color: #A0A4B0; font-size: 0.85rem; word-break: break-all;'>{st.session_state['filename']}</p>", unsafe_allow_html=True)
        st.markdown(f"<p style='color: #6B7080; font-size: 0.8rem;'>Pages: {st.session_state['page_count']}</p>", unsafe_allow_html=True)
    else:
        st.markdown("⚪ **No Document**")
        
    st.markdown("<div style='position: absolute; bottom: 20px; color: #6B7080; font-size: 0.8rem;'>Built with ❤️ and AI</div>", unsafe_allow_html=True)

page_id = NAV_PAGES[selected_page]

try:
    if page_id == "home":
        render_home_page()
    elif page_id == "upload":
        render_upload_page()
    elif page_id == "summary":
        render_summary_page()
    elif page_id == "assistant":
        render_assistant_page()
    elif page_id == "analytics":
        render_analytics_page()
    elif page_id == "export":
        render_export_page()
except Exception as e:
    st.error(f"An error occurred: {e}")
