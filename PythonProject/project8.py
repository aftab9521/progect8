# app.py
import streamlit as st

# Title
st.title("My First Streamlit App")

# Header
st.header("Welcome to Streamlit!")

# Text
st.write("This is a simple app to understand how Streamlit works.")

# Input
name = st.text_input("Enter your name:")

# Button
if st.button("Greet Me"):
    st.success(f"Hello, {name}! 👋")

# Slider
age = st.slider("Select your age:", 1, 100, 25)
st.write(f"You selected age: {age}")

# Checkbox
if st.checkbox("Show extra info"):
    st.info("Streamlit is super easy and fun to use!")

