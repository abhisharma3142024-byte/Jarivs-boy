import streamlit as st
import requests

st.title("Jarvis Assistant")

user_input = st.text_input("Ask anything:")

if st.button("Send"):
    if user_input:
        response = requests.post("https://abhisharma111222.app.n8n.cloud/webhook/jarvis-voice", 
                                 json={"message": user_input}).
        if response.status_code == 200:
            st.write("Response:", response.text)
        else:
            st.write("Error occurred.")
