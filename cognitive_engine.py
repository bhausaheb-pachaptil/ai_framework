from plugins import detect_intent
from database import search_database
from ai_core import generate_ai_response
from domain import detect_domain

def process_request(user_input):

    intent = detect_intent(user_input)

    # Domain check
    if detect_domain(user_input):
        print("Domain knowledge applied")

    if intent == "faq":
        answer = search_database(user_input)
        if answer:
            return answer

    return generate_ai_response(user_input)