import json
import random

# Load intents
with open('intents.json', 'r', encoding='utf-8') as file:
    intents = json.load(file)

def get_response(user_input):
    user_input = user_input.lower()

    for intent in intents['intents']:
        for pattern in intent['patterns']:
            if all(word in user_input for word in pattern.lower().split()):
                return random.choice(intent['responses'])

    # If no match found
    fallback_responses = [
        "I'm not sure I understand. Could you please rephrase?",
        "Sorry, I don't have that information yet. Try asking about registration, licensing, or contact details.",
        "Hmm... I'm still learning! You can also check the KMPDC website for more details."
    ]
    return random.choice(fallback_responses)
