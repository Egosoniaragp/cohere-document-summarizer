import os
import cohere
import streamlit as st

st.set_page_config(page_title="Cohere Document Summarizer", page_icon="📄")
st.title("Cohere Document Summarizer")
st.write("Paste long text or notes below to generate a clear, plain-language 3-sentence summary.")

# Uses your saved Streamlit secret first, or lets a visitor enter their own key
api_key = st.secrets.get("CO_API_KEY", os.getenv("CO_API_KEY", ""))
if not api_key:
    api_key = st.text_input("Enter your Cohere API Key", type="password")

doc = st.text_area("Paste text to summarize:", height=220, placeholder="Paste an article, report, or meeting notes here...")

if st.button("Summarize"):
    if not api_key:
        st.warning("Please enter a Cohere API key to run the summarizer.")
    elif not doc.strip():
        st.warning("Please paste some text first.")
    else:
        with st.spinner("Summarizing..."):
            try:
                co = cohere.Client(api_key)
                response = co.chat(
                    message=f"Summarize this text in plain, clear language in 3 sentences: {doc}"
                )
                st.subheader("Summary")
                st.write(response.text)
            except Exception as e:
                st.error(f"Could not generate summary: {e}")
