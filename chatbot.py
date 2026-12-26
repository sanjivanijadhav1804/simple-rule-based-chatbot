import re

from rules import DEFAULT_RESPONSES, find_intent


def clean_user_message(message):
    """Clean a message by removing extra spaces and making it lowercase."""
    # strip() removes spaces at the beginning and end.
    # split() and join() replace many spaces with one normal space.
    cleaned_message = " ".join(str(message).strip().split())
    cleaned_message = cleaned_message.lower()
    cleaned_message = re.sub(r"[^\w\s]", " ", cleaned_message)
    cleaned_message = " ".join(cleaned_message.split())
    return cleaned_message.lower()


def generate_chatbot_response(user_message):
    """Process a user message and generate a chatbot response."""
    normalized_message = clean_user_message(user_message)

    # Do not send an empty message to the rule engine.
    if normalized_message == "":
        return "Please type a message first."

    matching_rule = find_intent(normalized_message)

    if matching_rule is not None:
        return matching_rule["response"]

    # Use the length of the message to choose a friendly fallback response.
    response_number = len(normalized_message) % len(DEFAULT_RESPONSES)
    return DEFAULT_RESPONSES[response_number]
