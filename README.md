# 📚 StudySphere AI – Intelligent PDF Chatbot

StudySphere AI is an AI-powered PDF question-answering application that allows users to upload PDF documents and interact with their content through natural language questions.

The application uses **Retrieval-Augmented Generation (RAG)** to retrieve relevant information from uploaded documents and generate context-based answers using the Groq language model.

## 🚀 Features

- **PDF Upload:** Upload PDF documents directly into the application.
- **Text Extraction:** Extracts text from PDFs using PyPDFLoader.
- **Text Chunking:** Splits large documents into smaller chunks for efficient processing.
- **Semantic Search:** Finds relevant information using HuggingFace embeddings and FAISS.
- **AI-Powered Answers:** Uses Groq LLM to generate answers based on retrieved PDF content.
- **Context-Based Responses:** Answers questions using the uploaded document rather than relying on unrelated information.
- **Interactive Interface:** Simple and user-friendly interface built with Streamlit.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | User interface |
| LangChain | RAG workflow and LLM integration |
| Groq API | AI-powered response generation |
| HuggingFace | Text embeddings |
| FAISS | Vector database and similarity search |
| PyPDFLoader | PDF text extraction |
| python-dotenv | Environment variable management |

## ⚙️ How It Works

StudySphere AI follows a Retrieval-Augmented Generation (RAG) pipeline.

1. **Upload PDF:** The user uploads a PDF document.
2. **Extract Text:** PyPDFLoader extracts the document content.
3. **Split Text:** The extracted text is divided into smaller chunks.
4. **Generate Embeddings:** HuggingFace converts text chunks into numerical vectors.
5. **Store Vectors:** FAISS stores the vectors for efficient similarity search.
6. **Retrieve Information:** Relevant chunks are retrieved based on the user's question.
7. **Generate Answer:** Groq LLM generates an answer using the retrieved context.

## 📂 Project Structure

```text
StudySphere-AI/
│
├── app.py
├── rag.py
├── requirements.txt
├── .gitignore
├── README.md
└── .env
```

**Note:** The `.env` file is stored locally and must not be uploaded to GitHub.

## 💻 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/shuklakanak0514-byte/StudySphere-AI.git
```

### 2. Open the Project Folder

```bash
cd StudySphere-AI
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure API Key

Create a `.env` file in the project directory and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from [Groq Console](https://console.groq.com/keys).

### 7. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🎯 Project Objective

The main objective of StudySphere AI is to make document reading and information retrieval easier. Instead of manually searching through lengthy PDF documents, users can ask questions and receive relevant answers quickly.

## 🔮 Future Enhancements

- Support for multiple PDF uploads.
- Chat history and conversation memory.
- Improved document summarization.
- Downloadable answers and notes.
- Enhanced user interface.
- Deployment as a public web application.

## 👩‍💻 Developed With

**StudySphere AI**  
An academic project demonstrating the practical implementation of Retrieval-Augmented Generation, semantic search and Large Language Models.

---

⭐ If you find this project interesting, feel free to explore and contribute!
