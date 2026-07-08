import streamlit as st
from code_reviewer import review_code

st.set_page_config(page_title="AI CODE REVIEWER", page_icon="💻",layout="wide")

st.title("💻 AI CODE REVIEWER using Grok API")

code = st.text_area("paste your code here", height=400)

if st.button("review code"):
    if not code.strip():
        st.warning (" please paste your code ")
    else:
        with st.spinner("reviewing..."):
            result = review_code(code)
            st.markdown(result)