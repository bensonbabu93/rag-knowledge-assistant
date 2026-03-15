# RAG Knowledge Assistant

A lightweight **Retrieval Augmented Generation (RAG) system** that answers questions from documents using **embeddings, FAISS vector search, and LLaMA 3 via the Groq API**.

The application allows users to upload documents and ask questions about them through an interactive **Streamlit web interface**.

---

# Demo

### Upload Documents

![Upload Screen](assets/upload_screen.png)

### Ask Questions

![Answer Demo](assets/answer_demo.png)

---

# Project Overview

Large Language Models (LLMs) often generate answers without verifying information sources. This can lead to hallucinations.

**Retrieval Augmented Generation (RAG)** solves this by retrieving relevant information from documents and providing that context to the LLM before generating a response.

This project implements a **document question-answering assistant** using a RAG pipeline.

---

# Architecture

Document(s) → Text Chunking → Embeddings (Sentence Transformers) → FAISS Vector Index

User Question → Query Embedding → Similarity Search → Relevant Context

Context + Question → LLaMA 3 (Groq API) → Generated Answer

---

# Features

• Multi-document ingestion (TXT files)
• Text chunking for semantic retrieval
• Embedding generation using Sentence Transformers
• Vector similarity search using FAISS
• Retrieval Augmented Generation (RAG) pipeline
• LLM integration via Groq (LLaMA 3.1)
• Persistent FAISS vector index for faster startup
• Source attribution showing retrieved context
• Streamlit web interface for interactive usage

---

# Web Interface

The project includes a **Streamlit web application** that allows users to interact with the RAG system from a browser.

Users can:

• Upload one or multiple documents
• Ask natural language questions
• Receive AI-generated answers grounded in document content
• View the retrieved sources used to generate the answer

---

# Project Structure

```
rag-knowledge-assistant
│
├── assets
│   ├── upload_screen.png
│   └── answer_demo.png
│
├── data
│   └── sample_document.txt
│
├── src
│   ├── document_loader.py
│   ├── embedder.py
│   ├── vector_store.py
│   ├── rag_pipeline.py
│   └── llm_client.py
│
├── vector_index
│
├── app.py
├── main.py
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```

---

# Installation

Clone the repository:

```
git clone https://github.com/bensonbabu93/rag-knowledge-assistant.git
cd rag-knowledge-assistant
```

Create virtual environment:

```
python -m venv venv
```

Activate environment:

Windows:

```
venv\Scripts\activate
```

Mac/Linux:

```
source venv/bin/activate
```

Install dependencies:

```
pip install -r requirements.txt
```

---

# Setup Groq API Key

Create a `.env` file in the project root.

```
GROQ_API_KEY=your_api_key_here
```

You can obtain a free API key from:

https://console.groq.com/

---

# Run the Application

Launch the Streamlit web app:

```
streamlit run app.py
```

The application will open at:

```
http://localhost:8501
```

---

# Example Interaction

User question:

```
What ethical concerns are mentioned?
```

Assistant response:

```
Algorithmic bias
Lack of transparency
Privacy risks
```

The system retrieves relevant document chunks and generates an answer grounded in those sources.

---

# Tech Stack

Python
Sentence Transformers
FAISS
Groq API (LLaMA 3.1)
Streamlit
NumPy
PyPDF

---

# Possible Improvements

• Support for PDF and DOCX documents
• Multi-user knowledge bases
• Hybrid search (BM25 + embeddings)
• Cloud deployment

---

# Author

Benson Babu
IT Student | Aspiring AI / Data Engineer
