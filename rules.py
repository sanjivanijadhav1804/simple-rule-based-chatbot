# This file stores every chatbot intent and its predefined answer.
# The chatbot does not learn; it only compares the cleaned message to these patterns.

import re


INTENT_RULES = [
    {
        "name": "deployment",
        "patterns": (
            r"\bhow to deploy ai project\b",
            r"\bhow can i deploy my project\b",
            r"\bdeploy my chatbot\b",
            r"\bhow do i deploy (?:my|a|an)? ?(?:chatbot|ai|project)\b",
        ),
        "response": (
            "For a simple local project, a common path is to prepare the code, "
            "create a requirements.txt file, upload it to a hosting service, "
            "and connect it to a deployment platform."
        ),
    },
    {
        "name": "jokes",
        "patterns": (
            r"\btell me (?:a|some) joke\b",
            r"\bmake me laugh\b",
            r"\bsay something funny\b",
        ),
        "response": "Why did the computer stay cold? It left its Windows open! 😄",
    },
    {
        "name": "well_being",
        "patterns": (
            r"\bhow (?:are|r) you(?: doing)?\b",
            r"\bhow is everything\b",
        ),
        "response": "I'm doing great, thank you! I'm ready to help you. How are you?",
    },
    {
        "name": "feeling_good",
        "patterns": (
            r"\bi am (?:fine|good)\b",
            r"\bdoing well\b",
            r"\bi feel great\b",
        ),
        "response": "That is wonderful to hear! I'm glad things are going well.",
    },
    {
        "name": "name",
        "patterns": (
            r"\bwhat is your name\b",
            r"\bwho are you\b",
            r"\bintroduce yourself\b",
        ),
        "response": "My name is Simple Chatbot. I use simple rules to answer your questions.",
    },
    {
        "name": "capabilities",
        "patterns": (
            r"\bwhat can you do\b",
            r"\bwhat are your features\b",
            r"\bhelp me\b",
        ),
        "response": (
            "I can greet you, answer questions about my name and abilities, "
            "chat about how you are feeling, share a joke, and discuss deployment basics."
        ),
    },
    {
        "name": "gratitude",
        "patterns": (
            r"\bthank you\b",
            r"\bthanks(?: a lot)?\b",
        ),
        "response": "You're welcome! I'm happy to help.",
    },
    {
        "name": "goodbye",
        "patterns": (
            r"\bgoodbye\b",
            r"\bbye\b",
            r"\bsee you\b",
            r"\btalk to you later\b",
        ),
        "response": "Goodbye! Have a wonderful day.",
    },
    {
        "name": "age",
        "patterns": (
            r"\bhow old are you\b",
            r"\bwhat is your age\b",
        ),
        "response": "I do not have an age. I am a Python program created to follow rules.",
    },
    {
        "name": "greeting",
        "patterns": (
            r"\bhello\b",
            r"\bhi\b",
            r"\bhey\b",
            r"\bgood morning\b",
            r"\bgood evening\b",
        ),
        "response": "Hello! Nice to meet you. How can I help?",
    },
]


DEFAULT_RESPONSES = (
    "I'm sorry, I don't understand that yet. Please try a covered question.",
    "I don't know that one from my rules yet. You can ask What can you do?",
    "I am a rule-based chatbot, so I can only answer simple questions I have learned.",
)


def find_intent(normalized_message):
    """Return the first matching intent. The list is ordered from specific to general."""
    for rule in INTENT_RULES:
        for pattern in rule["patterns"]:
            if re.search(pattern, normalized_message):
                return rule
    return None
