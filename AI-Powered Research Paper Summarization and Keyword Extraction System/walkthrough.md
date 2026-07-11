# Project Walkthrough: ResearchLens AI

I have successfully built the complete **AI-Powered Research Paper Summarization and Keyword Extraction System**. To bypass the quota limits encountered by the parallel subagents during the server restart, I took over and built the entire system sequentially.

## 🌟 What Was Built

### 1. Modern SaaS UI (Streamlit)
- **Home Page**: A beautiful landing page with glassmorphism cards and gradient text.
- **Upload Page**: Drag-and-drop PDF upload with size validation and interactive extraction progress.
- **Summary Page**: Select between BART (high quality) or T5 (fast) models, and view semantic (KeyBERT) vs statistical (TF-IDF) keywords.
- **Analytics Page**: Rich document statistics and Plotly charts (Top Terms, Sentence Length distribution, Word Clouds).
- **Export Page**: Customizable downloads in PDF, DOCX, and TXT formats, backed by a SQLite history database.

### 2. Robust Backend Architecture
- **PDF Extraction**: Uses `pdfplumber` for superior handling of academic multi-column layouts, with `PyPDF2` as a fallback.
- **NLP Preprocessing**: SpaCy pipeline combined with NLTK for robust tokenization, lemmatization, and noise filtering.
- **Summarization Engine**: Chunking strategy for long documents to bypass transformer token limits.
- **Keyword Extraction**: Uses sentence-transformers (KeyBERT) with MMR for diversity, combined with traditional TF-IDF.

### 3. Comprehensive Documentation & Testing
- Full `README.md` and detailed `docs/` folder (Installation, User Guide, Developer Guide, API Docs).
- Core unit test stubs setup using `pytest` in the `tests/` directory.

## 🚀 How to Run

1. Open your terminal and navigate to the project directory:
   ```bash
   cd "c:\Users\vardh\Desktop\NLP AI-Powered Research Paper Summarization and Keyword Extraction System"
   ```
2. Create a virtual environment and install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Download required NLP models:
   ```bash
   python -m spacy download en_core_web_sm
   python -c "import nltk; nltk.download('punkt_tab'); nltk.download('stopwords'); nltk.download('wordnet')"
   ```
4. Start the application:
   ```bash
   streamlit run app.py
   ```

> [!TIP]
> The first time you run the app, HuggingFace models (BART/T5) and KeyBERT models will be downloaded automatically. This might take a few minutes, but they are cached for blazing fast loads on subsequent runs!
