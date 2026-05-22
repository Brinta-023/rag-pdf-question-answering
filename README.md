````md
# RAG PDF Question Answering System

An end-to-end Retrieval-Augmented Generation (RAG) application for semantic question answering over PDF documents using LangChain, FAISS, HuggingFace embeddings, Ollama (Mistral), and Streamlit.

This system allows users to upload a PDF, ask natural language questions about the document, retrieve semantically relevant context, and generate grounded responses using a local Large Language Model (LLM).

---

# Features

- Dynamic PDF upload
- Semantic chunk retrieval using FAISS
- HuggingFace sentence embeddings
- Local LLM inference using Ollama + Mistral
- Grounded response generation
- Retrieval transparency (view retrieved chunks)
- Hallucination reduction through prompt grounding
- Streamlit-based interactive UI
- Session-based vectorstore caching
- Expandable retrieved context display

---

# Tech Stack

- Python
- LangChain
- FAISS
- HuggingFace Embeddings
- Ollama
- Mistral
- Streamlit
- PyPDF
- Sentence Transformers

---

# System Architecture

```text
PDF
↓
PDF Loader
↓
Text Chunking
↓
Embeddings
↓
FAISS Vector Store
↓
Semantic Retrieval
↓
Context Injection
↓
Mistral LLM (Ollama)
↓
Grounded Answer
↓
Streamlit UI
````

---

# Project Structure

```text
RAGPROJECT/
│
├── app.py
├── rag_pipeline.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── sample.pdf
│
├── notebook/
│   └── pdf.ipynb
│
└── assets/
    ├── ui.png
    ├── retrieval.png
    └── upload.png
```

---

# How It Works

## 1. PDF Loading

The uploaded PDF is parsed using LangChain's `PyPDFLoader`.

## 2. Chunking

The extracted text is split into overlapping semantic chunks using:

```python
RecursiveCharacterTextSplitter
```

Chunking helps:

* preserve semantic context
* handle LLM token limits
* improve retrieval efficiency

---

## 3. Embedding Generation

Each chunk is converted into dense semantic vectors using:

```text
all-MiniLM-L6-v2
```

from Sentence Transformers.

Embeddings allow semantic similarity search instead of exact keyword matching.

---

## 4. Vector Storage

The embeddings are indexed using FAISS for fast similarity search.

---

## 5. Retrieval

Relevant chunks are retrieved using semantic search and injected into the LLM prompt as contextual grounding.

---

## 6. Grounded Generation

Retrieved context is passed to the Mistral LLM running locally through Ollama.

The system uses prompt grounding to reduce hallucinations and force context-aware answering.

---

## 7. Response Display

The generated answer and retrieved chunks are displayed through a Streamlit interface with expandable retrieval transparency.

---

# Installation

## Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/rag-pdf-question-answering.git

cd rag-pdf-question-answering
```

---

## Create Virtual Environment

```bash
python -m venv .venv
```

### Activate Environment

#### Windows

```bash
.venv\Scripts\activate
```

#### Linux / Mac

```bash
source .venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Install Ollama

Download Ollama:

[Ollama Official Website](https://ollama.com?utm_source=chatgpt.com)

Pull the Mistral model:

```bash
ollama pull mistral
```

Run Ollama:

```bash
ollama serve
```

---

# Run the Application

```bash
streamlit run app.py
```

---

# Example Questions

* What is the objective of this research?
* Explain the forward diffusion process.
* Why do traditional single-label metrics fail in weakly labeled classification?
* What Mel-spectrogram parameters were used?
* Explain the diffusion augmentation pipeline.
* What optimizer was used during training?
* Explain how semantic retrieval works in this system.

---

# Screenshots

## Main Interface

![Main UI](assets/ui.png)

---

## Retrieved Context Transparency

![Retrieved Context](assets/retrieval.png)

---

## Dynamic PDF Upload

![PDF Upload](assets/upload.png)

---

# Key Learnings

This project helped explore:

* Retrieval-Augmented Generation (RAG)
* Semantic search
* Embedding spaces
* Vector databases
* Chunking tradeoffs
* Retrieval quality analysis
* Hallucination reduction
* Grounded prompting
* Local LLM deployment
* Streamlit state management
* Explainable AI systems

---

# Challenges Faced

* Retrieval failures for vague semantic queries
* Chunk size vs retrieval precision tradeoffs
* Hallucination control
* Streamlit rerun recomputation
* Local dependency management
* Embedding consistency
* PDF extraction noise and formatting issues

---

# Future Improvements

* Add page number citations
* Hybrid retrieval (BM25 + embeddings)
* Query rewriting
* Metadata-aware chunking
* Multi-PDF retrieval
* Conversation memory
* Cloud deployment
* Authentication and user sessions
* Reranking models for retrieval optimization

---

# Resume Description

Built an end-to-end Retrieval-Augmented Generation (RAG) application for semantic PDF question answering using LangChain, FAISS, HuggingFace embeddings, Ollama (Mistral), and Streamlit. Implemented semantic retrieval, grounded prompting, retrieval transparency, dynamic PDF ingestion, and local LLM inference while analyzing chunking tradeoffs, retrieval quality, and hallucination reduction strategies.

---

# License

This project is intended for educational and research purposes.

```
```
