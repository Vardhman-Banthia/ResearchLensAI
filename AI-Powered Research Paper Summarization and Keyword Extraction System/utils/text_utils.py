import re
import nltk
from nltk.tokenize import sent_tokenize

def clean_text(text: str) -> str:
    """Remove special characters, fix encoding issues, normalize whitespace."""
    if not text:
        return ""
    # Remove excessive newlines and spaces
    text = re.sub(r'\n{3,}', '\n\n', text)
    text = re.sub(r' {2,}', ' ', text)
    # Remove null bytes
    text = text.replace('\x00', '')
    return text.strip()

def chunk_text(text: str, max_tokens: int = 1024) -> list[str]:
    """Split text into chunks by sentences that fit within max_tokens."""
    # Approximate 1 token ~= 4 chars for splitting
    max_chars = max_tokens * 4
    try:
        sentences = sent_tokenize(text)
    except:
        # Fallback if nltk not loaded
        sentences = text.split('. ')
    
    chunks = []
    current_chunk = []
    current_len = 0
    
    for sent in sentences:
        sent_len = len(sent)
        if current_len + sent_len > max_chars and current_chunk:
            chunks.append(' '.join(current_chunk))
            current_chunk = [sent]
            current_len = sent_len
        else:
            current_chunk.append(sent)
            current_len += sent_len
            
    if current_chunk:
        chunks.append(' '.join(current_chunk))
        
    return chunks

def estimate_reading_time(text: str, wpm: int = 200) -> float:
    """Return reading time in minutes."""
    words = len(text.split())
    return max(1.0, round(words / wpm, 1))

def truncate_text(text: str, max_length: int = 500) -> str:
    """Truncate with '...' at sentence boundary if possible."""
    if len(text) <= max_length:
        return text
    truncated = text[:max_length]
    last_period = truncated.rfind('.')
    if last_period > 0:
        return truncated[:last_period + 1] + "..."
    return truncated + "..."

def count_words(text: str) -> int:
    return len(text.split())

def count_sentences(text: str) -> int:
    try:
        return len(sent_tokenize(text))
    except:
        return len(text.split('. '))

def extract_paragraphs(text: str) -> list[str]:
    return [p.strip() for p in text.split('\n\n') if p.strip()]

def format_number(num: int) -> str:
    return f"{num:,}"

def format_time(minutes: float) -> str:
    if minutes < 60:
        return f"{int(minutes)} min"
    hrs = int(minutes // 60)
    mins = int(minutes % 60)
    if mins == 0:
        return f"{hrs} hr"
    return f"{hrs} hr {mins} min"
