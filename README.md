# Simple Rule-Based Chatbot

This beginner project uses Python and Streamlit to create a genuine rule-based chatbot. It does not call an AI service or use machine learning. It compares cleaned user text with saved intent patterns and returns a predefined response.

## Project Files

```text
Simple_Rule_Based_Chatbot/
    app.py
    chatbot.py
    rules.py
    requirements.txt
    README.md
```

### app.py

`app.py` creates the visible website and manages the conversation.

It includes:

- A blue, lavender, and white theme.
- A robot header and welcome section.
- Rounded user and chatbot message bubbles.
- A modern Streamlit chat input.
- Suggested-question buttons.
- A Clear Chat button.
- Conversation history in `st.session_state`.

`app.py` sends each user message to `generate_chatbot_response()` in `chatbot.py`.

### chatbot.py

`chatbot.py` processes user messages.

It:

- Removes text at the beginning and end.
- Converts text to lowercase.
- Replaces several spaces with one space.
- Removes punctuation.
- Returns a message for empty input.
- Calls `find_intent()` in `rules.py`.
- Generates a fallback response when no intent matches.

Important beginner concepts:

- A function is reusable instructions.
- `return` sends a value back to the caller.
- `if` makes a decision.
- `import` gets code from another Python file.

### rules.py

`rules.py` is the rule engine. It contains intent patterns and responses.

The chatbot recognizes ten intents:

1. Greeting
2. Well-being
3. Name
4. Capabilities
5. Gratitude
6. Goodbye
7. Feeling good
8. Deployment
9. Jokes
10. Age

The rules are ordered from specific to general. This makes deployment, joke, and feeling phrases more specific than the general greeting rule. Regular expressions are used with word boundaries so `hi` will not accidentally match inside an unrelated word.

### requirements.txt

This file lists Streamlit:

```text
streamlit>=1.30.0
```

No API key or paid service is needed.

### README.md

This file contains setup, testing, and maintenance instructions.

## Message Flow

```text
User
  -> app.py receives the message
  -> chatbot.py cleans the message
  -> rules.py searches ordered intent patterns
  -> chatbot.py gets a predefined or fallback response
  -> app.py adds both messages to chat history
  -> The interface displays them
```

Example:

1. The user types `HELLO`.
2. `chatbot.py` removes punctuation and converts it to `hello`.
3. `rules.py` finds the greeting intent.
4. `chatbot.py` returns the greeting response.
5. `app.py` displays the user and chatbot messages.

## Install Python

If Python is not installed:

1. Visit https://www.python.org/downloads/
2. Download a recent Python 3 release.
3. Run the installer.
4. Check **Add Python to PATH**.

Check the installation:

```powershell
python --version
```

If `python` does not work, try:

```powershell
py --version
```

## Create and Activate a Virtual Environment

Open PowerShell in the project folder:

```powershell
cd C:\Users\Admin\Downloads\Simple_Rule_Based_Chatbot
python -m venv .venv
```

Activate it:

```powershell
.venv\Scripts\Activate.ps1
```

If PowerShell blocks script activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

Command Prompt users can activate with:

```bat
.venv\Scripts\activate.bat
```

## Install Packages

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Run the Updated Chatbot

```powershell
streamlit run app.py
```

Open:

```text
http://localhost:8501
```

Stop the app with `Ctrl+C`.

## Test Inputs

| Input | Expected intent |
|---|---|
| hello | Greeting |
| HELLO | Greeting |
| Hey there | Greeting |
| how are you | Well-being |
| how are you doing | Well-being |
| i am fine | Feeling good |
| what is your name | Name |
| who are you | Name |
| thank you | Gratitude |
| bye | Goodbye |
| tell me a joke | Joke |
| how to deploy AI project | Deployment |
| random unknown question | Friendly fallback |
| empty message | Type-a-message prompt |

Try the suggested question buttons too. Press **Clear Chat** to remove the conversation.

## Why Messages Do Not Duplicate

The app stores a message as `pending_message` when a suggestion or chat input is used. It then:

1. Adds the user message once.
2. Generates one chatbot response.
3. Clears `pending_message`.
4. Refreshes the screen.

This separates receiving a message from processing it and prevents duplicate entries.

## Common Errors

### Streamlit is not recognized

Activate `.venv` and install requirements:

```powershell
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### Python is not recognized

Reinstall Python and select **Add Python to PATH**. Try `py` instead of `python`.

### Port 8501 is already in use

```powershell
streamlit run app.py --server.port 8502
```

Visit `http://localhost:8502`.

### Module not found

Make sure the virtual environment is active and run:

```powershell
python -m pip install -r requirements.txt
```
