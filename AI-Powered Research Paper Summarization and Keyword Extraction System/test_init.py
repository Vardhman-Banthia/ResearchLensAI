import sys
sys.path.append(".")
from backend.rag_engine import setup_rag_pipeline
from backend.config import GEMINI_API_KEY

print(f"Loaded Key: {GEMINI_API_KEY}")
try:
    setup_rag_pipeline(["This is a test page."])
    print("Success!")
except Exception as e:
    import traceback
    traceback.print_exc()
