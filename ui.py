import streamlit as st
import requests


st.set_page_config(page_title="Medi Bot", page_icon="💊")

st.title("💊 Medi Bot")
st.write("Ask your health questions...")

session_id = st.text_input("Session ID", value="user1")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])


user_input = st.chat_input("Type your message...")

if user_input:
   
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

  
    try:
        response = requests.post(
            "http://127.0.0.1:8000/chat",
            json={
                "message": user_input,
                "session_id": session_id
            }
        )

        bot_reply = response.json().get("response", "Error")

    except Exception as e:
        bot_reply = f"Error: {e}"

   
    st.session_state.messages.append({"role": "assistant", "content": bot_reply})
    with st.chat_message("assistant"):
        st.markdown(bot_reply)