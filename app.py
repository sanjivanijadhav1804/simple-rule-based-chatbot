import streamlit as st

from chatbot import generate_chatbot_response


st.set_page_config(
    page_title="Simple Rule-Based Chatbot",
    page_icon="🤖",
    layout="centered",
)

# A session_state list keeps old messages while the app is open.
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "pending_message" not in st.session_state:
    st.session_state.pending_message = ""

st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #f7fbff 0%, #f5f1ff 100%);
    }
    .block-container {
        max-width: 860px;
        padding-top: 2rem;
    }
    .chat-header {
        background: linear-gradient(135deg, #dcecff 0%, #e9deff 100%);
        border: 1px solid #d7ddf7;
        border-radius: 22px;
        padding: 18px 22px;
        margin-bottom: 14px;
        box-shadow: 0 8px 24px rgba(95, 120, 170, 0.10);
        display: flex;
        align-items: center;
        gap: 14px;
    }
    .robot-avatar {
        width: 54px;
        height: 54px;
        border-radius: 18px;
        background: #ffffff;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 30px;
        box-shadow: 0 4px 14px rgba(86, 105, 172, 0.14);
    }
    .header-title {
        color: #26324b;
        font-size: 28px;
        font-weight: 800;
        margin: 0;
    }
    .header-status {
        color: #66728a;
        font-size: 14px;
        margin-top: 2px;
    }
    .welcome-box {
        background: rgba(255, 255, 255, 0.92);
        border: 1px solid #e4e5f3;
        border-radius: 18px;
        padding: 16px 20px;
        margin: 8px 0 14px 0;
        color: #4a5570;
        line-height: 1.55;
        box-shadow: 0 6px 18px rgba(112, 123, 168, 0.08);
    }
    [data-testid="stChatMessage"] {
        border-radius: 18px;
        padding: 10px 14px;
        margin-bottom: 8px;
        border: 1px solid rgba(220, 224, 244, 0.9);
    }
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {
        background: #dcecff;
    }
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]) {
        background: #ffffff;
    }
    div.stButton > button {
        border: 1px solid #d8dcef;
        border-radius: 999px;
        background: #ffffff;
        color: #4f5c7a;
        padding: 0.45rem 0.85rem;
        font-weight: 600;
        box-shadow: 0 3px 10px rgba(95, 110, 158, 0.07);
    }
    div.stButton > button:hover {
        border-color: #9fb7ea;
        color: #3e5fa8;
        background: #f4f8ff;
    }
    [data-testid="stChatInput"] {
        border-radius: 18px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="chat-header">
        <div class="robot-avatar">🤖</div>
        <div>
            <p class="header-title">Simple Rule-Based Chatbot</p>
            <div class="header-status">Online · Ready to chat</div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="welcome-box">Hello! 👋 Welcome to Simple Chatbot. '
    "I'm here to answer your questions. How can I help you today?</div>",
    unsafe_allow_html=True,
)

clear_button, _ = st.columns([1, 5])
with clear_button:
    if st.button("Clear Chat", use_container_width=True):
        st.session_state.chat_history = []
        st.session_state.pending_message = ""
        st.rerun()

# Suggested questions make it easy for a beginner to try the chatbot.
st.markdown("**Suggested questions**")
suggestions = [
    "Hello",
    "How are you?",
    "What is your name?",
    "What can you do?",
    "Tell me a joke",
]

suggestion_columns = st.columns(len(suggestions))
for column, suggestion in zip(suggestion_columns, suggestions):
    with column:
        if st.button(suggestion, use_container_width=True):
            st.session_state.pending_message = suggestion
            st.rerun()

# Show all saved messages, oldest message first.
for message in st.session_state.chat_history:
    avatar = "🤖" if message["role"] == "assistant" else "🧑"
    with st.chat_message(message["role"], avatar=avatar):
        st.write(message["content"])

# chat_input waits for text and sends it using Streamlit's built-in box.
user_message = st.chat_input("Type your message here...")

if user_message:
    st.session_state.pending_message = user_message
    st.rerun()

# Process one pending message only. This prevents duplicate chat entries.
if st.session_state.pending_message:
    message_to_process = st.session_state.pending_message
    st.session_state.pending_message = ""

    st.session_state.chat_history.append({
        "role": "user",
        "content": message_to_process,
    })

    chatbot_response = generate_chatbot_response(message_to_process)

    st.session_state.chat_history.append({
        "role": "assistant",
        "content": chatbot_response,
    })

    st.rerun()
