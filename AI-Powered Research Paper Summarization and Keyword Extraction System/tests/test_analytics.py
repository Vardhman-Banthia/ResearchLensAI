from backend.analytics_engine import compute_document_analytics

def test_compute_document_analytics():
    text = "This is a simple test sentence. Here is another."
    stats = compute_document_analytics(text)
    assert stats['word_count'] == 9
    assert stats['sentence_count'] == 2
