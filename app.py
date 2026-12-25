import streamlit as st
import os
from dotenv import load_dotenv
from anthropic import Anthropic

# Load API key from .env (local) or Streamlit secrets (deployed)
load_dotenv()
api_key = os.getenv("ANTHROPIC_API_KEY")
if not api_key:
    try:
        api_key = st.secrets["ANTHROPIC_API_KEY"]
    except Exception:
        st.error("No API key found. Set ANTHROPIC_API_KEY in .env or Streamlit secrets.")
        st.stop()

# Initialize Claude client
client = Anthropic(auth_token=api_key)

# Page config
st.set_page_config(
    page_title="Claude Chat",
    page_icon="🤖",
    layout="centered"
)

# Header
st.title("Claude Chat")
st.caption("Project 2 in my AI engineering journey — Streamlit interface for the Anthropic Claude API, with conversation memory.")

# Sidebar with clear button
with st.sidebar:
    st.subheader("Settings")
    if st.button("Clear chat"):
        st.session_state.messages = []
        st.rerun()
    
    st.divider()
    st.caption("Built by Ben Matthews")
    st.caption("[GitHub repo](https://github.com/benjaminmatthews890-lgtm/claude-streamlit-chat)")

# Initialize chat history in session state (persists across reruns)
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display all previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Input at the bottom
if user_input := st.chat_input("Ask Claude something..."):
    # Add user message to history and display it
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)
    
    # Get Claude's response (sending full conversation history for context)
    with st.chat_message("assistant"):
        with st.spinner("Claude is thinking..."):
            response = client.messages.create(
                model="claude-opus-4-7",
                max_tokens=1024,
                messages=st.session_state.messages,
            )
            answer = response.content[0].text
        st.markdown(answer)
    
    # Save Claude's response to history
    st.session_state.messages.append({"role": "assistant", "content": answer})