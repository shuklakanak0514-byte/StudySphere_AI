
import streamlit as st
from rag import process_pdf, create_vector_store, search_pdf

# Page configuration
st.set_page_config(
    page_title="StudySphere AI",
    page_icon="📚",
    layout="wide"
)

# Main heading
st.title("📚 StudySphere AI")
st.subheader("Your Personal AI Learning Assistant")

st.write(
    "Upload your study PDF and let AI help you "
    "understand your learning material."
)

st.divider()

# PDF upload
uploaded_file = st.file_uploader(
    "Upload your PDF notes",
    type=["pdf"]
)

# Process PDF
if uploaded_file is not None:

    st.success(f"Uploaded: {uploaded_file.name}")

    if st.button("Process PDF"):

        try:
            with st.spinner("Reading your PDF..."):

                chunks = process_pdf(uploaded_file)

                if not chunks:
                    st.warning("No readable text found in this PDF.")
                else:
                    st.session_state["chunks"] = chunks

                    st.success("PDF text extracted successfully!")

                    with st.spinner("Creating embeddings and FAISS database..."):

                        vector_store = create_vector_store(chunks)

                        st.session_state["vector_store"] = vector_store

                    st.success("FAISS vector database created successfully!")

        except Exception as e:
            st.error(f"Error processing PDF: {e}")


# Display extracted information
if "chunks" in st.session_state:

    chunks = st.session_state["chunks"]

    st.subheader("📄 Extracted PDF Information")

    st.write(f"Total text chunks: {len(chunks)}")

    for i, chunk in enumerate(chunks[:5]):

        page = chunk.metadata.get("page", 0) + 1

        with st.expander(f"Chunk {i+1} | Page {page}"):

            st.write(chunk.page_content)


# STEP 4: Ask questions from uploaded PDF

if "vector_store" in st.session_state:

    st.divider()

    st.subheader("💬 Ask Your PDF")

    question = st.text_input(
        "Enter your question:"
    )

    if st.button("Search PDF"):

        if question:

            with st.spinner("Searching your PDF..."):

                results = search_pdf(
                    st.session_state["vector_store"],
                    question
                )

            st.success("Relevant information found!")

            for i, result in enumerate(results):

                page = result.metadata.get("page", 0) + 1

                with st.expander(f"Result {i+1} | Page {page}"):

                    st.write(result.page_content)

        else:
            st.warning("Please enter a question.")

