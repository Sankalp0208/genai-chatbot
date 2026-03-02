from dotenv import load_dotenv
import streamlit as st
from langchain_groq import ChatGroq

#load environment variables from .env file
load_dotenv() #no need to mention path of dotenv as its in same folder

# streamlit page setup

st.set_page_config(
  page_title="chatbot💭",
  page_icon="🤖",
  layout="centered",
)
st.title("🤖 AI Chatbot 💭")

#initiate chat history
if "chat_history" not in st.session_state:
  st.session_state.chat_history = [] # usung this method to store chat history in session state so that it persists across user interactions. i.e it does not get restart / forget  again when we reload entire code

# show chat history
for message in st.session_state.chat_history:
  with st.chat_message(message["role"]):
    st.markdown(message["content"])
    
# Llm initiate
llm = ChatGroq(
  model="llama-3.3-70b-versatile",
  temperature=0.0,
)

#input box
user_prompt = st.chat_input("Ask Chatbot...")

if user_prompt:
  st.chat_message("user").markdown(user_prompt)
  st.session_state.chat_history.append({"role": "user", "content": user_prompt})
  
  response = llm.invoke(
    input = [{"role": "system", "content":"You are a helpful assistant"}, *st.session_state.chat_history]
  )
  
  assistant_response = response.content
  st.session_state.chat_history.append({"role": "assistant", "content": assistant_response})
  
  with st.chat_message("assistant"):
    st.markdown(assistant_response)
  