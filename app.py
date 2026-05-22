import streamlit as st

from rag_pipeline import (
    setup_vectorstore,
    ask_question
)

st.title("📄 RAG PDF Question Answering System")

uploaded_file = st.file_uploader("Upload PDF File",
                                 type="pdf")

if "vectorstore" not in st.session_state:
    st.session_state.vectorstore = None

if uploaded_file is not None:

    if st.session_state.vectorstore is None:

        with open("temp.pdf", "wb") as f:

            f.write(uploaded_file.read())

        with st.spinner("Processing PDF..."):

            vectorstore = setup_vectorstore(
                "temp.pdf"
            )

            st.session_state.vectorstore = vectorstore

        st.success("PDF processed successfully!")

if st.button("Reset PDF"):

    st.session_state.vectorstore = None


query = st.text_input(
    "Ask a question about the PDF:"
)

if query and st.session_state.vectorstore:

    with st.spinner("Generating answer..."):

        response, results = ask_question(
            query,
            st.session_state.vectorstore
        )

    st.subheader("Answer")

    st.write(response)

    st.subheader("Retrieved Context")

    for i, doc in enumerate(results):

        with st.expander(f"Chunk {i+1}"):
            st.write(doc.page_content)

