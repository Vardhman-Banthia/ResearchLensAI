from backend.keyword_extractor import extract_keywords_tfidf

def test_extract_keywords_tfidf():
    text = "Machine learning is a subset of artificial intelligence."
    kws = extract_keywords_tfidf(text, top_n=2)
    assert isinstance(kws, list)
