import streamlit as st

st.title("This is Title")

name = st.text_input("Enter your name")
if st.button("Submit"):
    st.session_state["greet_name"] = name

# Display greeting if it exists
if "greet_name" in st.session_state:
    st.write("Hello,", st.session_state["greet_name"])


if st.button('Send Balloon'):
    st.balloons()