from backend.preprocessor import clean_noise

def test_clean_noise():
    text = "Check this http://example.com and user@email.com"
    cleaned = clean_noise(text)
    assert "http://example.com" not in cleaned
    assert "user@email.com" not in cleaned
