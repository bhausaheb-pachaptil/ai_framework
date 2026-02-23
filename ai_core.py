# def generate_ai_response(text):

#     text = text.lower()

#     responses = {
#         "hello": "Hi 👋 How can I help you?",
#         "how are you": "I am fine 🙂",
#         "what is ai": "AI means Artificial Intelligence.",
#         "bye": "Goodbye! Have a nice day.",
#         "thank you": "You're welcome! If you have any more questions, feel free to ask.",
#         "Bhausaheb Pachpatil": "Bhausaheb Pachpatil is a well-known figure in the field of education and social work. He has made significant contributions to the development of educational institutions and has been actively involved in various social initiatives aimed at improving the lives of underprivileged communities.",
#         "Bhausaheb": "Bhausaheb is Good Boy."
#     }

#     for key in responses:
#         if key in text:
#             return responses[key]

#     return "Sorry, I am still learning."

from transformers import pipeline

# simple lightweight AI model
generator = pipeline("text-generation", model="distilgpt2")

def generate_ai_response(text):

    result = generator(
        text,
        max_length=50,
        num_return_sequences=1
    )

    return result[0]["generated_text"]