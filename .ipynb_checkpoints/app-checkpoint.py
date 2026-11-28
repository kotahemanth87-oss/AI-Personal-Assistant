import streamlit as st

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="AI Personal Assistant",
    page_icon="🤖",
    layout="wide"
)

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

    user_message = st.text_input(
        "Type your message"
    )

    if st.button("Send"):

        st.write("You said:")

        st.success(user_message)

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