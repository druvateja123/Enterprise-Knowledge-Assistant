import streamlit as st
from chatbot import ask_question

st.set_page_config(
    page_title="Enterprise Knowledge Assistant",
    page_icon="📚",
    layout="wide"
)

# ---------- Sidebar ----------
with st.sidebar:
    st.title("📚 Enterprise AI")
    st.markdown("---")
    st.write("### Features")
    st.write("✅ PDF Document Search")
    st.write("✅ Semantic Search")
    st.write("✅ Llama 3.2")
    st.write("✅ ChromaDB")
    st.write("✅ Source Citation")

    st.markdown("---")

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# ---------- Main Page ----------
st.title("📚 Enterprise Knowledge Assistant")

st.markdown("""
Ask questions about your enterprise documents.

Supported documents include:

- Employee Handbook
- Leave Policy
- IT Security Policy
- Work From Home Policy
- Code of Conduct
""")

st.divider()

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("Ask a question about your documents...")

if question:

    st.session_state.messages.append(
        {
            "role":"user",
            "content":question
        }
    )

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("Searching enterprise documents..."):

            answer = ask_question(question)

            st.markdown(answer)

    st.session_state.messages.append(
        {
            "role":"assistant",
            "content":answer
        }
    )