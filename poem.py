import streamlit as st
import pandas as pd 
import time
from google import genai
from key import GoogleApi

def cook_food(prompt):
    if prompt:
        msg = st.toast("Gathering ideas...")
        time.sleep(0.5)
        msg = st.toast("Generating ...")
        time.sleep(0.5)
        msg = st.toast("Ready!", icon="🥞")
        time.sleep(0.5)
        st.write("So you want to prepare a poem today.")
        time.sleep(0.5)
        st.write("Let's see how you can make it.")
        response = client.models.generate_content(
            model="gemini-2.5-flash", 
            contents=f"write the poem on this points: {prompt}")
        st.write(response.text)

# a function to pull up images goes here
# I will write this function later 

if __name__=="__main__":
    API_KEY = GoogleApi.poemKey
    # initialize the client
    client = genai.Client(api_key=API_KEY)
    # title 
    st.title("Poem Generator")
    prompt = st.chat_input("What's cooking?")
    cook_food(prompt)