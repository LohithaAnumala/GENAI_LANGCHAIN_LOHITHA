# GENAI_LANGCHAIN_LOHITHA
GENAI_LANGCHAIN_LOHITHA_PROJECT

📄 PDF Knowledge Chatbot using Open-Source LLMs & LangChain
🔹 Overview

This project is a Generative AI–powered PDF chatbot that answers user questions based on the content of PDF documents. It uses open-source Large Language Models (LLMs) and follows a Retrieval-Augmented Generation (RAG) approach to provide accurate, context-aware responses without relying on proprietary or paid APIs.

The application is suitable for enterprise knowledge assistants, document Q&A, and internal information retrieval systems.

🔹 Key Features

PDF document ingestion and text chunking

Semantic retrieval using vector search

Open-source LLM–based response generation

Retrieval-Augmented Generation (RAG) pipeline

REST API built with Flask

Modular and extensible code structure

🔹 Architecture (High Level)

PDF documents are loaded and split into chunks

Chunks are indexed in a vector store for retrieval

User queries fetch relevant document context

Retrieved context is passed to an open-source LLM via LangChain

The generated response is returned through a Flask API

🔹 Open-Source LLMs

This project uses open-source transformer models from Hugging Face (e.g., FLAN-T5 or other lightweight instruction-tuned models).
The architecture allows easy replacement or upgrade of models based on system or deployment needs.

✅ No OpenAI or paid APIs are required.

🔹 Tech Stack

Language: Python

Backend Framework: Flask

LLM Orchestration: LangChain

LLMs: Open-Source Models (Hugging Face)

Vector Store: FAISS

PDF Processing: PyPDF

AI Concepts: Generative AI, LLMs, RAG

🔹 Project Structure
pdf-chatbot/
│
├── app.py
├── requirements.txt
├── README.md
│
├── data/
│   └── sample.pdf
│
└── utils/
    ├── pdf_loader.py
    └── qa_chain.py

🔹 API Usage
Endpoint

POST /chat

Request
{
  "question": "What is the document about?"
}

Response
{
  "answer": "Response generated using document context and open-source LLM"
}

🔹 Use Cases

Enterprise document knowledge assistant

Policy and compliance Q&A

HR and onboarding document search

Research and internal documentation support

🔹 Environment Notes

This project uses open-source ML libraries that may require system-level dependencies depending on OS and Python version.
The solution is deployment-ready for cloud or containerized environments where such dependencies are managed.

🔹 Future Enhancements

Multiple PDF upload support

Streamlit or web UI

Dockerized deployment

Improved embedding models

🔹 Author

Lohitha Anumala
System Engineer @ TCS | Generative AI & Open-Source LLM Enthusiast

🔹 Keywords

Generative AI · Open-Source LLMs · LangChain · Flask · RAG · PDF Chatbot · FAISS


ChatGPT
