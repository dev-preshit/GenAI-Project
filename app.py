import streamlit as st
from key import GoogleApi

st.header("Document")

if st.button("Write"):
    st.write("Writen")

if st.button("Success"):
    st.success("Successfully")

if st.button("Warning"):
    st.warning("Giving Warning")

if st.button("Error"):
    st.error("Error popped")


st.text_area("Write something")
if name := st.text_input("Your name"):
    st.radio("Your branch", ['AIML','CSE','AIDS','IT'])
    st.success(name)


if  st.button("Click"):
    st.warning("Welcome!")

img_upload = st.file_uploader("image", type=['jpg','png','jpeg'])

API = GoogleApi.GeminiApi   