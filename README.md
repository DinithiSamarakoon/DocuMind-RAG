# DocuMind-RAG

A Retrieval-Augmented Generation (RAG) application built with Streamlit, LangChain, FAISS, and OpenAI. The application allows users to upload documents and ask natural language questions about their content.

The system retrieves relevant document sections before generating responses, helping reduce hallucinations and improving answer accuracy.

---

## Features

* Upload PDF, TXT, and Markdown documents
* Automatic document parsing and text extraction
* Intelligent document chunking for efficient retrieval
* Local vector storage using FAISS
* Semantic search using OpenAI embeddings
* Context-aware question answering using Retrieval-Augmented Generation (RAG)
* Interactive web interface built with Streamlit

---

## How It Works

### 1. Document Upload

Users upload a PDF, TXT, or Markdown file through the Streamlit interface.

### 2. Document Processing

The application extracts text from the uploaded document and splits it into smaller chunks using Recursive Character Text Splitting.

Why?

* Large documents cannot fit directly into LLM context windows.
* Smaller chunks improve retrieval quality.
* Chunk overlap helps preserve context between sections.

### 3. Embedding Generation

Each document chunk is converted into a vector representation using OpenAI Embeddings.

Why?

* Embeddings capture semantic meaning.
* Similar content is stored close together in vector space.
* Enables semantic search instead of simple keyword matching.

### 4. Vector Storage

Embeddings are stored in a local FAISS vector database.

Why FAISS?

* Fast similarity search
* Lightweight and local
* Ideal for small and medium-sized RAG applications
* No external vector database required

### 5. Retrieval

When a user asks a question:

1. The question is converted into an embedding.
2. FAISS retrieves the most relevant document chunks.
3. Retrieved content is sent to the language model.

### 6. Answer Generation

The OpenAI language model generates an answer using only the retrieved document context.

This Retrieval-Augmented Generation workflow improves factual grounding and reduces hallucinations.

---

## Architecture

User Question

↓

OpenAI Embedding Model

↓

FAISS Similarity Search

↓

Relevant Document Chunks

↓

OpenAI LLM

↓

Generated Answer

---

## Technologies Used

| Component                | Technology        |
| ------------------------ | ----------------- |
| Frontend UI              | Streamlit         |
| LLM Framework            | LangChain         |
| Language Model           | OpenAI GPT Models |
| Embedding Model          | OpenAI Embeddings |
| Vector Database          | FAISS             |
| Document Processing      | PyPDF             |
| Configuration Management | python-dotenv     |
| Programming Language     | Python            |

---

## Installation

### Clone Repository

```bash
git clone https://github.com/DinithiSamarakoon/DocuMind-RAG.git
cd DocuMind-RAG
```

### Create Virtual Environment

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## API Key Configuration

Create a `.env` file in the project root.

Copy the contents of `.env.example` and replace the placeholder value with your own API key.

```env
OPENAI_API_KEY=your_api_key_here
```

Important:

* Do not commit `.env` files to GitHub.
* Keep API keys private.
* Generate your own OpenAI or compatible API key before running the application.

---

## Running the Application

```bash
streamlit run app.py
```

The application will start locally and can be accessed from:

```text
http://localhost:8501
```

---

## Project Structure

```text
DocuMind-RAG/
│
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── venv/
```

---

## Future Improvements

* Chat history and conversational memory
* Support for multiple document uploads
* Hybrid search (keyword + vector search)
* Metadata filtering
* Source citations in responses
* Cloud deployment on AWS
* Alternative embedding and LLM providers

---

## License

MIT License
