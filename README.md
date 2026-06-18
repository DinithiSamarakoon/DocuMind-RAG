# DocuMind-RAG

A Streamlit-based Retrieval-Augmented Generation (RAG) application that lets you upload documents and ask questions about them using natural language.

## Features

- Upload **PDF**, **TXT**, or **Markdown** files
- Automatically chunks and indexes document content into a local **FAISS** vector store
- Ask questions in natural language and get context-aware answers
- Powered by **LangChain** and **OpenAI** language models

## Tech Stack

| Layer | Tool |
|---|---|
| UI | Streamlit |
| LLM Orchestration | LangChain |
| Language Model | OpenAI (GPT) |
| Vector Store | FAISS (local) |
| Document Parsing | PyPDF, plain text |
| Environment Config | python-dotenv |

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/DinithiSamarakoon/DocuMind-RAG.git
cd DocuMind-RAG
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

```bash
cp .env.example .env
```

Open `.env` and add your OpenAI API key:

```
OPENAI_API_KEY=your-openai-api-key-here
```

### 5. Run the application

```bash
streamlit run app.py
```

## Project Structure

```
DocuMind-RAG/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variable template
├── .gitignore          # Files excluded from version control
└── README.md           # Project documentation
```

## License

MIT
