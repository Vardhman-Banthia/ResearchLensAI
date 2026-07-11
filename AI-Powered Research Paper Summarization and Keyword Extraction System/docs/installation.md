# Installation Guide

## Prerequisites
- Python 3.10 or higher
- Git
- At least 4GB of RAM (8GB+ recommended for BART model inference)

## Step 1: Clone the repository
```bash
git clone <repo-url>
cd ResearchLens
```

## Step 2: Create a virtual environment (Recommended)
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

## Step 3: Install dependencies
```bash
pip install -r requirements.txt
```

*Note: If you want to use GPU acceleration, you will need to install the CUDA version of PyTorch separately. The default requirements install the CPU version.*

## Step 4: Download NLP Models
The system requires specific SpaCy and NLTK models.
```bash
python -m spacy download en_core_web_sm
python -c "import nltk; nltk.download('punkt_tab'); nltk.download('stopwords'); nltk.download('wordnet')"
```

*Note: The HuggingFace summarization models (BART/T5) and KeyBERT models will be downloaded automatically the first time you run the application. This may take a few minutes depending on your internet connection.*

## Step 5: Run the application
```bash
streamlit run app.py
```
This will open the application in your default web browser at `http://localhost:8501`.
