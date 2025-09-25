# HR Policy RAG Chatbot

A Retrieval-Augmented Generation (RAG) chatbot that answers questions about HR policies using the provided HR policy document.

## Features

- Document ingestion and text extraction from PDF
- FAISS vector storage with BM25 re-ranking
- Query caching for performance
- Groq LLM integration for answer generation
- Streamlit web interface
- FastAPI backend
- Docker containerization

## Setup Instructions

### Prerequisites
- Python 3.9+
- VS Code
- Groq API key (free tier available)

### Step 1: Clone and Setup in VS Code

1. Create a new folder in VS Code called `hr-chatbot`
2. Save all the provided files in this folder
3. Create a `data` folder and place `HR-Policy.pdf` inside it

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt