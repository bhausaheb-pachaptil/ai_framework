# Domain knowledge layer

domain_words = ["order", "refund", "price", "shipping"]

def detect_domain(text):
    for word in domain_words:
        if word in text.lower():
            return True
    return False