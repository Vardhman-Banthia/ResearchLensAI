"""
Application constants and configuration.
"""

# ── App Metadata ──────────────────────────────────────────────
APP_NAME = "ResearchLens AI"
APP_VERSION = "1.0.0"
APP_DESCRIPTION = (
    "AI-Powered Research Paper Summarization & Keyword Extraction System"
)
APP_ICON = "🔬"

# ── Color Palette ─────────────────────────────────────────────
COLORS = {
    "primary": "#6C63FF",
    "primary_light": "#8B83FF",
    "primary_dark": "#4A42D4",
    "accent": "#00D2FF",
    "accent_green": "#00E676",
    "accent_orange": "#FF9100",
    "accent_pink": "#FF4081",
    "bg_dark": "#0E1117",
    "bg_card": "#1A1D23",
    "bg_card_hover": "#22252D",
    "border": "#2D3139",
    "text_primary": "#FAFAFA",
    "text_secondary": "#A0A4B0",
    "text_muted": "#6B7080",
    "success": "#00E676",
    "warning": "#FFB300",
    "error": "#FF5252",
    "gradient_start": "#6C63FF",
    "gradient_end": "#00D2FF",
}

# ── Model Configuration ──────────────────────────────────────
BART_MODEL_NAME = "facebook/bart-large-cnn"
T5_MODEL_NAME = "google/flan-t5-small"
KEYBERT_MODEL_NAME = "all-MiniLM-L6-v2"
SPACY_MODEL_NAME = "en_core_web_sm"

# ── Summary Length Presets ────────────────────────────────────
SUMMARY_PRESETS = {
    "Short (100-150 words)": {
        "max_length": 200,
        "min_length": 80,
        "label": "short",
    },
    "Medium (250-300 words)": {
        "max_length": 400,
        "min_length": 200,
        "label": "medium",
    },
    "Detailed (500+ words)": {
        "max_length": 700,
        "min_length": 400,
        "label": "detailed",
    },
}

# ── Keyword Extraction ───────────────────────────────────────
KEYWORD_COUNTS = {
    "Top 5": 5,
    "Top 10": 10,
    "Top 20": 20,
}
KEYWORD_NGRAM_RANGE = (1, 3)
KEYWORD_DIVERSITY = 0.7

# ── File Limits ───────────────────────────────────────────────
MAX_FILE_SIZE_MB = 50
ALLOWED_FILE_TYPES = ["pdf"]

# ── Reading Speed (WPM) ──────────────────────────────────────
ACADEMIC_READING_SPEED = 200

# ── Chart Styling ─────────────────────────────────────────────
PLOTLY_TEMPLATE = "plotly_dark"
PLOTLY_COLOR_SCALE = [
    "#6C63FF", "#8B83FF", "#00D2FF", "#00E676",
    "#FF9100", "#FF4081", "#FFD600", "#7C4DFF",
    "#448AFF", "#18FFFF",
]
WORDCLOUD_COLORMAP = "cool"
WORDCLOUD_WIDTH = 1000
WORDCLOUD_HEIGHT = 500

# ── Database ──────────────────────────────────────────────────
DATABASE_PATH = "data/research_papers.db"

# ── Session State Keys ────────────────────────────────────────
SK_UPLOADED_FILE = "uploaded_file"
SK_FILE_BYTES = "file_bytes"
SK_FILENAME = "filename"
SK_RAW_TEXT = "raw_text"
SK_CLEANED_TEXT = "cleaned_text"
SK_PREPROCESS_STATS = "preprocess_stats"
SK_SUMMARY = "summary"
SK_SUMMARY_MODEL = "summary_model"
SK_SUMMARY_LENGTH = "summary_length"
SK_KEYWORDS_KEYBERT = "keywords_keybert"
SK_KEYWORDS_TFIDF = "keywords_tfidf"
SK_ANALYTICS = "analytics"
SK_PAGE_COUNT = "page_count"
SK_PROCESSING_DONE = "processing_done"
SK_PAGES = "pages"
SK_CHAT_HISTORY = "chat_history"
SK_RAG_VECTORSTORE = "rag_vectorstore"

# ── Navigation ────────────────────────────────────────────────
NAV_PAGES = {
    "🏠 Home": "home",
    "📤 Upload & Process": "upload",
    "🤖 AI Assistant": "assistant",
    "📝 Summary": "summary",
    "📊 Analytics": "analytics",
    "📥 Export": "export",
}
