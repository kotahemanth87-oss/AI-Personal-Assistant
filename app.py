import streamlit as st
from modules.ai_engine import ask_ai_stream

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="AI Personal Assistant",
    page_icon="🤖",
    layout="wide"
)

if"messages" not in st.session_state:
    st.session_state.messages=[]

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.title("🤖 AI Assistant")

st.sidebar.info("Version 1.0")

menu = st.sidebar.selectbox(
    "Select Option",
    [
        "Home",
        "Chat",
        "Memory",
        "Settings"
    ]
)

# -----------------------------
# Home Page
# -----------------------------
if menu == "Home":

    st.title("🤖 AI Personal Assistant")

    st.write(
        "Welcome to your own AI Personal Assistant project."
    )

    st.success("Project setup completed successfully!")

    st.header("Features")

    st.markdown("""
    ✅ AI Chat

    ✅ Voice Assistant

    ✅ Long-Term Memory

    ✅ Open Applications

    ✅ Camera Support

    ✅ PDF Reader

    ✅ Image Understanding

    ✅ Settings
    """)

# -----------------------------
# Chat Page
# -----------------------------
elif menu == "Chat":

    st.title("💬 AI Chat")

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

user_message = st.text_input("Type your message")

if st.button("Send"):

    if user_message:

        st.session_state.messages.append(
            {
                "role": "user",
                "content": user_message
            }
        )

        with st.chat_message("assistant"):
            answer = st.write_stream(ask_ai_stream(user_message))

        st.session_state.messages.append(
    {
        "role": "assistant",
        "content": answer
    }
)
        st.rerun()

    else:
        st.warning("Please enter a message.")

# -----------------------------
# Memory Page
# -----------------------------
elif menu == "Memory":

    st.title("🧠 Memory")

    st.write("Memory module coming soon...")

# -----------------------------
# Settings Page
# -----------------------------
elif menu == "Settings":

    st.title("⚙️ Settings")

    st.write("Settings module coming soon...")