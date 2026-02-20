import streamlit as st 
import ollama
from dotenv import load_dotenv


load_dotenv()

# ------------------------------
# PAGE CONFIG
# ------------------------------
st.set_page_config(
    page_title="MruDha Agent", 
    page_icon=":robot_face:", 
    layout="wide",

    )
st.title("Ramakrishna Agent")

# ------------------------------
# CHAT HISTORY
# ------------------------------

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ------------------------------
# show chat history
# -----------------------------
user_prompt = st.chat_input("Enter your prompt here:")
if user_prompt:
    # Show user message in chat interface
    st.chat_message("user").markdown(user_prompt)
    st.session_state.chat_history.append(
        {"role": "user", "content": user_prompt}
    )
message= [{"role": "system", "content": "You are a helpful assistant who answers questions about Ramakrishna Paramahamsa, a 19th-century Indian mystic and saint. You provide accurate and concise information based on the knowledge available up to September 2021."}, {"role": "user", "content": user_prompt}]

# ------------------------------
#  LLM CALL
# -----------------------------
llm = ollama.chat(
    model="gemma2:2b",
    messages=message,
    )
assistant_response = llm["message"]["content"]
st.session_state.chat_history.append({"role": "assistant", "content": assistant_response})  

with st.chat_message("assistant"):
    st.markdown(assistant_response)

       


