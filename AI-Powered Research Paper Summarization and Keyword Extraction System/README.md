# 🔬 ResearchLens AI

![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.10+-blue.svg)
![Streamlit](https://img.shields.io/badge/streamlit-1.58.0-red.svg)

**AI-Powered Research Paper Summarization & Keyword Extraction System**

ResearchLens AI is a startup-grade SaaS application designed to help students, researchers, professors, and academicians quickly understand research papers.

## Features

- 📄 **PDF Processing:** Extracts text from multi-column academic PDFs using `pdfplumber`.
- 🧹 **Smart Preprocessing:** Cleans and normalizes text using `SpaCy` and `NLTK`.
- 📝 **AI Summarization:** Generates high-quality summaries using HuggingFace `BART` and `T5` models.
- 🔑 **Keyword Extraction:** Discovers important terms using `KeyBERT` and `TF-IDF`.
- 📊 **Document Analytics:** Provides rich statistics and beautiful `Plotly` visualizations.
- 📥 **Export Results:** Downloads comprehensive reports in PDF, DOCX, or TXT formats.

## Quick Start

```bash
# Clone the repository
git clone <repo-url>
cd ResearchLens

# Install dependencies
pip install -r requirements.txt

# Download required NLP models
python -m spacy download en_core_web_sm
python -c "import nltk; nltk.download('punkt_tab'); nltk.download('stopwords'); nltk.download('wordnet')"

# Run the app
streamlit run app.py
```

## Architecture

The application is built with a clean, modular architecture:
- `frontend/` - Streamlit UI components and pages
- `backend/` - Core processing logic (extraction, NLP, summarization)
- `models/` - Model loading and caching layer
- `utils/` - Shared utilities for text processing, visualization, and export

## Documentation

- [Installation Guide](docs/installation.md)
- [User Guide](docs/user_guide.md)
- [Developer Guide](docs/developer_guide.md)
- [API Documentation](docs/api_docs.md)
