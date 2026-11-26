
import os
import tempfile
import streamlit as st

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

load_dotenv()


# STEP 1: Read and split PDF
def process_pdf(uploaded_file):

    with tempfile.NamedTemporaryFile(
        delete=False, suffix=".pdf"
    ) as temp_file:

        temp_file.write(uploaded_file.getvalue())
        temp_path = temp_file.name

    try:
        loader = PyPDFLoader(temp_path)
        documents = loader.load()

        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )

        chunks = text_splitter.split_documents(documents)
        return chunks

    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)


# STEP 2: Load embedding model
@st.cache_resource
def get_embeddings():

    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )


# STEP 3: Create FAISS database
def create_vector_store(chunks):

    embeddings = get_embeddings()

    vector_store = FAISS.from_documents(
        documents=chunks,
        embedding=embeddings
    )

    return vector_store


# STEP 4: Search relevant information from PDF
def search_pdf(vector_store, question):

    results = vector_store.similarity_search(
        question,
        k=3
    )

    return results


# STEP 5: Initialize Groq model
def get_gemini_model():

    return ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0.3,
        api_key=os.getenv("GROQ_API_KEY")
    )


# STEP 6: Generate answer using Groq
def generate_answer(vector_store, question):

    # Retrieve relevant chunks
    results = search_pdf(vector_store, question)

    # Combine retrieved text
    context = "\n\n".join(
        [doc.page_content for doc in results]
    )

    # Create prompt
    prompt = ChatPromptTemplate.from_template("""
    Answer the question using only the context provided below.

    If the answer is not available in the context,
    say that the information is not available in the PDF.

    Context:
    {context}

    Question:
    {question}

    Answer:
    """)

    # Initialize Groq
    llm = get_gemini_model()

    # Generate response
    chain = prompt | llm

    response = chain.invoke({
        "context": context,
        "question": question
    })

    return response.content
