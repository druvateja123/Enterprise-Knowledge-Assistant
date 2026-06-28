Enterprise Knowledge Assistant

Overview

Enterprise Knowledge Assistant is a Retrieval-Augmented Generation (RAG) application that answers questions from enterprise PDF documents.

The application indexes PDF documents into a Chroma vector database using HuggingFace embeddings and generates answers with the Ollama Llama 3.2 language model. A Streamlit interface allows users to interact with the assistant.

---

Features

- PDF document ingestion
- Automatic text chunking
- ChromaDB vector database
- Semantic document retrieval
- Llama 3.2 response generation using Ollama
- Source citation with page numbers
- Streamlit web interface

---

Technology Stack

- Python 3.12
- Streamlit
- LangChain
- ChromaDB
- HuggingFace Embeddings
- Ollama
- Llama 3.2

---

Project Structure

AI_ENGG/
│
├── Data/
│   ├── Employee Handbook.pdf
│   ├── Leave Policy.pdf
│   ├── IT Security Policy.pdf
│   ├── Work From Home Policy.pdf
│   └── Code of Conduct.pdf
│
├── chroma_db/
├── ingest.py
├── chatbot.py
├── app.py
├── requirements.txt
└── README.md

---

Installation

Clone the repository

git clone <repository-url>
cd AI_ENGG

Create Virtual Environment

python -m venv venv

Activate the environment.

Windows

venv\Scripts\activate

---

Install Dependencies

pip install -r requirements.txt

---

Install Ollama

Download and install Ollama from:

https://ollama.com

Download the Llama 3.2 model.

ollama pull llama3.2

---

Build the Vector Database

python ingest.py

---

Run the Application

streamlit run app.py

The application opens at:

http://localhost:8501

---

Sample Questions

- What is the leave policy?
- What is the work from home policy?
- Explain the IT security policy.
- What is the employee code of conduct?

---

Architecture

PDF Documents

↓

Document Loader

↓

Text Chunking

↓

HuggingFace Embeddings

↓

Chroma Vector Database

↓

Retriever

↓

Llama 3.2 (Ollama)

↓

Streamlit User Interface

---

Assumptions

- Documents are stored inside the Data folder.
- Ollama is installed locally.
- Llama 3.2 model is downloaded before running the application.

---

Author

Panta Druva Teja