# NLP / Intent detection plugin

def detect_intent(text):
    text = text.lower()

    if "price" in text or "order" in text or "refund" in text:
        return "faq"

    return "ai_response"