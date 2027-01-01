import streamlit as st

from chatbot import reply

st.set_page_config(page_title="Cairn: AI Career Guide", page_icon="🧭")
st.title("Cairn")
st.caption("Tell me what you enjoy and what you are good at.")

if "history" not in st.session_state:
    st.session_state.history = []

for message in st.session_state.history:
    st.chat_message(message["role"]).write(message["content"])

if text := st.chat_input("Write here..."):
    st.session_state.history.append({"role": "user", "content": text})
    st.chat_message("user").write(text)
    try:
        with st.spinner("Thinking..."):
            answer = reply(st.session_state.history)
    except Exception as error:
        st.session_state.history.pop()
        st.error(f"Could not reach the model: {error}")
    else:
        st.session_state.history.append({"role": "assistant", "content": answer})
        st.chat_message("assistant").write(answer)
