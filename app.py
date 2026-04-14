import streamlit as st
from reviewer import review_code
from parser import parse_input

st.title("🧠 AI PR Reviewer")

st.write("Paste your code below and get a professional review:")

code_input = st.text_area("Paste Code Here", height=300)

if st.button("Review Code"):
    if code_input.strip() == "":
        st.warning("Please enter some code.")
    else:
        with st.spinner("Reviewing code..."):
            code = parse_input(code_input)
            result = review_code(code)

            st.subheader("📊 Review Result")
            st.write(result)