import streamlit as st

def inject_custom_css():
    css = """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    /* Global scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
        height: 8px;
    }
    ::-webkit-scrollbar-track {
        background: #0E1117; 
    }
    ::-webkit-scrollbar-thumb {
        background: #2D3139; 
        border-radius: 4px;
    }
    ::-webkit-scrollbar-thumb:hover {
        background: #6C63FF; 
    }
    
    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: rgba(26, 29, 35, 0.8) !important;
        backdrop-filter: blur(10px);
        border-right: 1px solid #2D3139;
    }
    
    /* Gradient Headers */
    .gradient-text {
        background: linear-gradient(90deg, #6C63FF, #00D2FF);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 700;
        margin-bottom: 0.5rem;
    }
    
    .hero-title {
        font-size: 3rem;
        background: linear-gradient(90deg, #6C63FF, #00D2FF, #00E676);
        background-size: 200% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: shimmer 3s linear infinite;
        font-weight: 800;
        text-align: center;
        padding-bottom: 20px;
    }
    
    @keyframes shimmer {
        to {
            background-position: 200% center;
        }
    }
    
    /* Glass Cards */
    .glass-card {
        background: rgba(26, 29, 35, 0.6);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 16px;
        padding: 24px;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        margin-bottom: 20px;
    }
    
    .glass-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 20px rgba(0, 0, 0, 0.3), 0 0 15px rgba(108, 99, 255, 0.2);
        border: 1px solid rgba(108, 99, 255, 0.4);
    }
    
    .glass-card h3 {
        color: #FAFAFA;
        margin-top: 0;
        font-size: 1.25rem;
        font-weight: 600;
    }
    
    .glass-card p {
        color: #A0A4B0;
        font-size: 0.95rem;
        line-height: 1.5;
    }
    
    /* Metric Cards */
    .metric-card {
        background: #1A1D23;
        border-left: 4px solid #6C63FF;
        border-radius: 8px;
        padding: 16px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        transition: all 0.3s ease;
    }
    
    .metric-card:hover {
        border-left: 4px solid #00D2FF;
        box-shadow: 0 6px 12px rgba(0, 210, 255, 0.1);
    }
    
    .metric-title {
        color: #A0A4B0;
        font-size: 0.85rem;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-bottom: 8px;
    }
    
    .metric-value {
        color: #FAFAFA;
        font-size: 1.8rem;
        font-weight: 700;
    }
    
    /* Badges */
    .keyword-badge {
        display: inline-block;
        padding: 6px 12px;
        margin: 4px;
        border-radius: 20px;
        background: rgba(108, 99, 255, 0.1);
        border: 1px solid rgba(108, 99, 255, 0.3);
        color: #FAFAFA;
        font-size: 0.85rem;
        transition: all 0.2s;
    }
    .keyword-badge:hover {
        background: rgba(108, 99, 255, 0.2);
        border-color: #6C63FF;
    }
    
    .badge-score {
        margin-left: 6px;
        color: #00E676;
        font-size: 0.75rem;
        font-weight: bold;
    }
    
    /* Primary Buttons overridden */
    .stButton > button[kind="primary"] {
        background: linear-gradient(90deg, #6C63FF, #00D2FF);
        border: none;
        border-radius: 8px;
        color: white;
        font-weight: 600;
        padding: 0.5rem 1.5rem;
        transition: all 0.3s ease;
    }
    
    .stButton > button[kind="primary"]:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(108, 99, 255, 0.4);
    }
    
    /* File uploader */
    [data-testid="stFileUploadDropzone"] {
        border: 2px dashed #2D3139;
        border-radius: 12px;
        background: rgba(26, 29, 35, 0.5);
        transition: all 0.3s ease;
    }
    [data-testid="stFileUploadDropzone"]:hover {
        border-color: #6C63FF;
        background: rgba(108, 99, 255, 0.05);
    }
    
    /* Custom Dividers */
    hr {
        border: 0;
        height: 1px;
        background: linear-gradient(90deg, transparent, #2D3139, transparent);
        margin: 2rem 0;
    }
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)
