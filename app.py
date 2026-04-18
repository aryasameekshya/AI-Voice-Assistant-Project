import streamlit as st
from speech_to_text import listen
from command_processor import process
from text_to_speech import speak

# Page config
st.set_page_config(page_title="AI Voice Assistant", page_icon="🎙️", layout="centered")

# Custom CSS (UI styling)
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
        color: white;
    }
    .stButton button {
        width: 100%;
        border-radius: 10px;
        height: 3em;
        background-color: #4CAF50;
        color: white;
        font-size: 16px;
    }
    </style>
""", unsafe_allow_html=True)

# Title
st.markdown("<h1 style='text-align: center;'>🎙️ AI Voice Assistant</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center;'>Speak or type your command below</p>", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("⚙️ Controls")

    if st.button("🧹 Clear Chat"):
        st.session_state.messages = []

    st.markdown("---")
    st.markdown("### Commands you can try:")
    st.markdown("""
    - Play songs  
    - Search AI  
    - Open YouTube  
    - Tell time  
    - Tell date  
    - Tell joke  
    """)

# 💬 Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Voice button
if st.button("🎤 Speak"):
    with st.spinner("Listening... 🎧"):
        command = listen()

    if command in ["timeout", "not_understood", "api_error"] or "mic_error" in command:
        st.error("❌ " + command)

    else:
        # 👤 User message
        st.session_state.messages.append({"role": "user", "content": command})

        with st.chat_message("user"):
            st.write(command)

        # Assistant response
        response = process(command)

        st.session_state.messages.append({"role": "assistant", "content": response})

        with st.chat_message("assistant"):
            st.write(response)

        speak(response)

# ⌨Text input
user_input = st.chat_input("Type your message...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.write(user_input)

    response = process(user_input)

    st.session_state.messages.append({"role": "assistant", "content": response})

    with st.chat_message("assistant"):
        st.write(response)

    speak(response)