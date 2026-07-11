import streamlit as st
import traceback
from backend.rag_engine import setup_rag_pipeline, generate_answer, RAGInitializationError
from utils.constants import (
    SK_PROCESSING_DONE, SK_FILENAME, SK_PAGE_COUNT, 
    SK_PAGES, SK_CHAT_HISTORY, SK_RAG_VECTORSTORE
)

def render_assistant_page():
    st.markdown("<h1 class='gradient-text'>🧠 Intelligent Research Assistant</h1>", unsafe_allow_html=True)
    
    # ---------------------------------------------------------
    # 1. FIRST-TIME USER EXPERIENCE (ONBOARDING)
    # ---------------------------------------------------------
    if not st.session_state.get(SK_PROCESSING_DONE) or not st.session_state.get(SK_PAGES):
        st.markdown(
            """
            <div style="padding: 2rem; background-color: #1A1D23; border-radius: 10px; border: 1px solid #2D3139; margin-top: 20px;">
                <h3 style="color: #FAFAFA; margin-top: 0;">Welcome to your AI Research Assistant</h3>
                <p style="color: #A0A4B0; font-size: 1.1rem; margin-bottom: 2rem;">
                    Upload a document to activate your personal academic assistant. Here is how it works:
                </p>
                
                <div style="display: flex; flex-direction: column; gap: 15px;">
                    <div style="display: flex; gap: 15px; align-items: center;">
                        <div style="background: #6C63FF; color: white; width: 30px; height: 30px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-weight: bold;">1</div>
                        <div style="color: #FAFAFA;"><strong>Upload</strong> a research paper in PDF format.</div>
                    </div>
                    <div style="display: flex; gap: 15px; align-items: center;">
                        <div style="background: #6C63FF; color: white; width: 30px; height: 30px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-weight: bold;">2</div>
                        <div style="color: #FAFAFA;">The AI builds a highly optimized, <strong>searchable knowledge base</strong>.</div>
                    </div>
                    <div style="display: flex; gap: 15px; align-items: center;">
                        <div style="background: #6C63FF; color: white; width: 30px; height: 30px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-weight: bold;">3</div>
                        <div style="color: #FAFAFA;">Ask complex questions in <strong>natural language</strong>.</div>
                    </div>
                    <div style="display: flex; gap: 15px; align-items: center;">
                        <div style="background: #6C63FF; color: white; width: 30px; height: 30px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-weight: bold;">4</div>
                        <div style="color: #FAFAFA;">Receive precise answers backed by explicit <strong>source citations</strong>.</div>
                    </div>
                </div>
            </div>
            """, 
            unsafe_allow_html=True
        )
        return

    # ---------------------------------------------------------
    # 2. STATUS & KNOWLEDGE BASE DASHBOARD
    # ---------------------------------------------------------
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("### Status")
        if "rag_error" in st.session_state and st.session_state["rag_error"]:
            step = st.session_state.get("rag_error_msg", "Unknown Step")
            reason = st.session_state.get("rag_error_reason", "Unknown Reason")
            st.markdown(
                f"❌ **Failed During:**<br>{step}<br><br>**Reason:**<br>{reason}", 
                unsafe_allow_html=True
            )
        elif not st.session_state.get(SK_RAG_VECTORSTORE):
            st.markdown("🟡 **Pending Initialization**")
        else:
            st.markdown("🟢 **AI Ready**")
            
        st.markdown("### Assistant Mode")
        mode = st.radio("Select interaction style:", ["Beginner", "Researcher"], horizontal=True, label_visibility="collapsed")
        
        st.markdown("### Capabilities")
        st.markdown(
            """
            <ul style="color: #A0A4B0; font-size: 0.9rem; list-style-type: none; padding-left: 0;">
                <li>✓ Answer document-specific questions</li>
                <li>✓ Generate context-aware responses</li>
                <li>✓ Provide page-level source citations</li>
                <li>✓ Maintain conversation context</li>
            </ul>
            """, 
            unsafe_allow_html=True
        )

    with col2:
        st.markdown("### Knowledge Base")
        st.markdown(
            f"""
            <div style="padding: 1.5rem; background-color: #1A1D23; border-radius: 10px; border: 1px solid #2D3139;">
                <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 15px;">
                    <span style="font-size: 1.5rem;">📄</span>
                    <strong style="color: #FAFAFA; word-break: break-all;">{st.session_state.get(SK_FILENAME)}</strong>
                </div>
                <div style="color: #A0A4B0; font-size: 0.9rem; display: grid; grid-template-columns: 1fr; gap: 8px;">
                    <div><strong>Pages:</strong> {st.session_state.get(SK_PAGE_COUNT)}</div>
                    <div><strong>Chunks Indexed:</strong> {st.session_state.get("rag_chunk_count", "Pending...")}</div>
                    <div><strong>Embedding Model:</strong> Gemini Embeddings</div>
                    <div><strong>Status:</strong> {"Indexed" if st.session_state.get(SK_RAG_VECTORSTORE) else "Not Indexed"}</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # ---------------------------------------------------------
    # 3. INITIALIZATION
    # ---------------------------------------------------------
    if not st.session_state.get(SK_RAG_VECTORSTORE) and not st.session_state.get("rag_error"):
        if st.button("🚀 Initialize AI Assistant", type="primary", use_container_width=True):
            status_container = st.empty()
            def update_progress(msg):
                status_container.markdown(f"🟡 **{msg}...**")
                
            try:
                vectorstore, chunk_count = setup_rag_pipeline(
                    st.session_state[SK_PAGES],
                    progress_callback=update_progress
                )
                st.session_state[SK_RAG_VECTORSTORE] = vectorstore
                st.session_state["rag_chunk_count"] = chunk_count
                st.session_state[SK_CHAT_HISTORY] = []
                st.session_state["rag_error"] = False
                st.session_state["rag_error_msg"] = ""
                st.rerun()
            except RAGInitializationError as e:
                st.session_state["rag_error"] = True
                st.session_state["rag_error_msg"] = e.step_name
                st.session_state["rag_error_reason"] = e.reason
                st.rerun()
            except Exception as e:
                print(f"Unknown RAG Initialization Error: {traceback.format_exc()}")
                st.session_state["rag_error"] = True
                st.session_state["rag_error_msg"] = "Unknown Error"
                st.session_state["rag_error_reason"] = str(e)
                st.rerun()
                    
    if "rag_error" in st.session_state and st.session_state["rag_error"]:
        st.error("The AI Assistant is currently unavailable. Please check the backend logs or contact the administrator.")
        return

    if not st.session_state.get(SK_RAG_VECTORSTORE):
        return

    st.markdown("---")
    
    # ---------------------------------------------------------
    # 4. CHAT INTERFACE
    # ---------------------------------------------------------
    st.write("Hello! I'm your AI Research Assistant. I can answer questions about the uploaded research paper, explain complex concepts in simple terms, summarize sections, and provide evidence-based answers with source citations.")
    st.markdown("<br>", unsafe_allow_html=True)

    # Initialize chat history if not exists
    if SK_CHAT_HISTORY not in st.session_state or st.session_state[SK_CHAT_HISTORY] is None:
        st.session_state[SK_CHAT_HISTORY] = []

    # Display Chat History
    for message in st.session_state[SK_CHAT_HISTORY]:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            if "sources" in message:
                with st.expander("View Source Citations"):
                    for doc in message["sources"]:
                        st.markdown(f"**Page {doc.metadata.get('page', '?')}**")
                        st.caption(doc.page_content)

    # Question Input
    user_q = st.chat_input("Ask a question about this paper...")

    if user_q:
        # Display User Message
        with st.chat_message("user"):
            st.markdown(user_q)
        
        # Add to history
        st.session_state[SK_CHAT_HISTORY].append({"role": "user", "content": user_q})
        
        # Generate and Display AI Response
        with st.chat_message("assistant"):
            with st.spinner("Processing Research Paper..."):
                try:
                    answer, source_docs = generate_answer(
                        vectorstore=st.session_state[SK_RAG_VECTORSTORE],
                        question=user_q,
                        chat_history=st.session_state[SK_CHAT_HISTORY][:-1],
                        mode=mode
                    )
                    
                    st.markdown(answer)
                    
                    if source_docs:
                        with st.expander("View Source Citations"):
                            for doc in source_docs:
                                st.markdown(f"**Page {doc.metadata.get('page', '?')}**")
                                st.caption(doc.page_content)
                                
                    # Add AI response to history
                    st.session_state[SK_CHAT_HISTORY].append({
                        "role": "assistant", 
                        "content": answer,
                        "sources": source_docs
                    })
                    
                except Exception as e:
                    print(f"RAG Generation Error: {traceback.format_exc()}")
                    st.error("The AI Assistant is currently unavailable. Please contact the administrator.")
