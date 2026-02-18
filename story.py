import streamlit as st
import pandas as pd 
import time
from google import genai
from key import GoogleApi

def cook_food(prompt, author):
    if prompt:
        msg = st.toast("Gathering ideas...")
        time.sleep(2)
        msg = st.toast("Cooking characters...")
        time.sleep(2)
        msg = st.toast("Ready!", icon="🥞")
        time.sleep(2)
        st.write(f"So you want to prepare {prompt} today.")
        time.sleep(1)
        st.write("Let's see how you can make it.")
        response = client.models.generate_content(
            model="gemini-2.5-flash", 
            contents=f"Write a summarized recipe on {[prompt, author]}")
        st.write(response.text)

# a function to pull up images goes here
# I will write this function later 

if __name__=="__main__":
    API_KEY = GoogleApi.storyKey
    # initialize the client
    client = genai.Client(api_key=API_KEY)
    author = "Willem"
    # title 
    st.title("Story Generator")
    prompt = st.chat_input("What's your Imagination")
    cook_food(prompt, author)