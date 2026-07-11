# API Documentation

This outlines the internal Python API for backend modules.

## `backend.pdf_extractor`
- `extract_text(file_bytes: bytes) -> dict`: Extracts text and metadata from a PDF file.

## `backend.preprocessor`
- `preprocess_text(text: str) -> dict`: Cleans text, removes stopwords, and performs lemmatization.

## `backend.summarizer`
- `class Summarizer(model_name: str)`: Wraps a HuggingFace summarization pipeline.
- `Summarizer.summarize(text: str, max_length: int, min_length: int) -> str`: Generates a summary, automatically chunking long documents.

## `backend.keyword_extractor`
- `extract_keywords_keybert(text: str, top_n: int) -> list[dict]`: Extracts semantic keywords.
- `extract_keywords_tfidf(text: str, top_n: int) -> list[dict]`: Extracts statistical keywords.

## `backend.analytics_engine`
- `compute_document_analytics(text: str) -> dict`: Computes word counts, reading time, and token frequencies.
