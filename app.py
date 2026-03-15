import streamlit as st
from src.rag_pipeline import RAGPipeline

st.set_page_config(page_title="RAG Knowledge Assistant")

st.title("📄 RAG Knowledge Assistant")
st.write("Upload documents and ask questions about them.")

# Initialize session state
if "rag" not in st.session_state:
    st.session_state.rag = None


uploaded_files = st.file_uploader(
    "Upload TXT documents",
    type=["txt"],
    accept_multiple_files=True
)

# Build index
if uploaded_files and st.session_state.rag is None:

    combined_text = ""

    for file in uploaded_files:
        combined_text += file.read().decode("utf-8") + "\n"

    rag = RAGPipeline()
    rag.build_or_load_index(combined_text)

    st.session_state.rag = rag

    st.success("Documents indexed successfully!")


# Ask questions
if st.session_state.rag:

    question = st.text_input("Ask a question about the documents")

    if question:

        with st.spinner("Thinking..."):
            answer, sources = st.session_state.rag.query(question)

        st.subheader("Answer")
        st.write(answer)

        st.subheader("Sources")

        for i, chunk in enumerate(sources, 1):
            st.markdown(f"**Source {i}:**")
            st.write(chunk)