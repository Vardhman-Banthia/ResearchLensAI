import streamlit as st
import subprocess
import sys
import nltk
from keybert import KeyBERT
import spacy
from utils.constants import BART_MODEL_NAME, T5_MODEL_NAME, KEYBERT_MODEL_NAME, SPACY_MODEL_NAME
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer

@st.cache_resource(show_spinner=False)
def load_summarization_model(model_name: str):
    with st.spinner(f"Loading summarization model {model_name}..."):
        tokenizer = AutoTokenizer.from_pretrained(model_name)
        model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
        return {"model": model, "tokenizer": tokenizer}

@st.cache_resource(show_spinner=False)
def load_keybert_model():
    with st.spinner("Loading KeyBERT model..."):
        return KeyBERT(model=KEYBERT_MODEL_NAME)

@st.cache_resource(show_spinner=False)
def load_spacy_model():
    with st.spinner("Loading SpaCy model..."):
        try:
            nlp = spacy.load(SPACY_MODEL_NAME)
        except OSError:
            subprocess.check_call([sys.executable, "-m", "spacy", "download", SPACY_MODEL_NAME])
            nlp = spacy.load(SPACY_MODEL_NAME)
        return nlp

@st.cache_resource(show_spinner=False)
def load_nltk_data():
    with st.spinner("Downloading NLTK data..."):
        nltk.download('punkt_tab', quiet=True)
        nltk.download('punkt', quiet=True)
        nltk.download('stopwords', quiet=True)
        nltk.download('wordnet', quiet=True)
    return True

def get_model_info() -> dict:
    return {
        "BART": BART_MODEL_NAME,
        "T5": T5_MODEL_NAME,
        "KeyBERT": KEYBERT_MODEL_NAME,
        "SpaCy": SPACY_MODEL_NAME
    }
