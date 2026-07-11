from backend.summarizer import get_t5_summarizer

print("Loading model...")
summarizer = get_t5_summarizer()

text = "This is a test document. It contains some text that needs to be summarized. We are testing if the summarizer pipeline bypass works correctly using the direct AutoModelForSeq2SeqLM approach instead of the pipeline abstraction."

print("Summarizing...")
summary = summarizer.summarize(text)
print("Summary:", summary)
