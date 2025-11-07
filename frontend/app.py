import streamlit as st
import requests
from datetime import datetime

# --- CONFIG ---
st.set_page_config(page_title="AI Procurement Assistant", page_icon="💬", layout="wide")

API_URL = "http://127.0.0.1:8000/chat"  # your FastAPI endpoint

# --- SIDEBAR ---
st.sidebar.title("AI Procurement System 💼")
st.sidebar.markdown("""
Interact with your AI assistant to perform procurement tasks:
- 🧾 Create or modify PRs  
- ✅ Check compliance  
- 📊 Analyze vendor performance  
""")
st.sidebar.divider()
st.sidebar.caption("Powered by TCS GenAI • LangChain • FastAPI • Streamlit")

# --- SESSION STATE ---
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "👋 Hi, I’m your AI Procurement Assistant. How can I help you today?"}
    ]

# --- CHAT DISPLAY ---
st.title("💬 AI Procurement Assistant")

chat_container = st.container()
with chat_container:
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            st.markdown(f"<div style='text-align:right; background:#007BFF; color:white; padding:8px 12px; border-radius:12px; margin:4px 0; display:inline-block;'>{msg['content']}</div>", unsafe_allow_html=True)
        else:
            st.markdown(f"<div style='text-align:left; background:#F1F1F1; color:#333; padding:8px 12px; border-radius:12px; margin:4px 0; display:inline-block;'>{msg['content']}</div>", unsafe_allow_html=True)

# --- USER INPUT ---
user_input = st.chat_input("Type your message here...")

if user_input:
    # Add user message
    st.session_state.messages.append({"role": "user", "content": user_input})

    try:
        # Call FastAPI backend
        payload = {"user_id": "demo_user", "message": user_input}
        response = requests.post(API_URL, json=payload)
        data = response.json()

        # Add assistant response
        reply_text = f"**({data['agent_used']})**: {data['response']}"
        st.session_state.messages.append({"role": "assistant", "content": reply_text})

    except Exception as e:
        st.error(f"Error connecting to backend: {e}")
        st.session_state.messages.append({
            "role": "assistant",
            "content": "⚠️ Sorry, I couldn’t reach the backend service. Please check if FastAPI is running."
        })

# --- REFRESH CHAT DISPLAY ---
st.rerun()
