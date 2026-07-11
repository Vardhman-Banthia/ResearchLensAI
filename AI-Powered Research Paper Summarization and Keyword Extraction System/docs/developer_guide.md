# Developer Guide

## Architecture Overview
ResearchLens AI follows a modular architecture separating the frontend UI (Streamlit) from backend processing logic.

- `app.py`: Main entry point configuring the Streamlit application.
- `frontend/`: Contains page rendering logic (`home.py`, `upload.py`, etc.) and CSS injection.
- `backend/`: Core business logic.
  - `pdf_extractor.py`: Handles PDF parsing using `pdfplumber` with a `PyPDF2` fallback.
  - `preprocessor.py`: Text cleaning and NLP processing via `SpaCy`.
  - `summarizer.py`: Wraps HuggingFace pipelines for inference.
  - `keyword_extractor.py`: Combines `KeyBERT` and TF-IDF methods.
  - `analytics_engine.py`: Computes NLP statistics using `NLTK`.
  - `database.py`: SQLite wrapper for upload history.
- `models/model_loader.py`: Centralized model caching using `@st.cache_resource` to avoid reloading massive models on every Streamlit rerun.
- `utils/`: Shared utilities for formatting, plotting, and exports.

## Adding a New Page
1. Create `frontend/new_page.py` with a `render_new_page()` function.
2. Add the page to the `NAV_PAGES` dictionary in `utils/constants.py`.
3. Import and route to the new page in `app.py`.

## Adding a New Summarization Model
1. Add the model HuggingFace ID to `utils/constants.py`.
2. Update `models/model_loader.py` if custom loading logic is required.
3. Update `backend/summarizer.py` to include a new factory function or class wrapper.
4. Add the model to the selectbox in `frontend/summary.py`.
