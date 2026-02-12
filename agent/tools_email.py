from langchain.tools import tool

@tool
def classify_email(text: str):
    """Classify email as spam or not spam"""
    spam_keywords = ["win", "free", "offer", "click"]
    score = sum(word in text.lower() for word in spam_keywords)
    return "SPAM" if score > 1 else "NOT SPAM"
