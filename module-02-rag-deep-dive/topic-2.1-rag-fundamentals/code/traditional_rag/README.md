# 📚 Traditional RAG — Foundations of Retrieval-Augmented Generation

[![GitHub Repository](https://img.shields.io/badge/GitHub-rag__notebooks-blue?logo=github)](https://github.com/AdarshChaudhary03/rag_notebooks)
[![LangChain](https://img.shields.io/badge/Framework-LangChain-green)](https://www.langchain.com/)
[![FAISS](https://img.shields.io/badge/VectorDB-FAISS-orange)](https://github.com/facebookresearch/faiss)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-brightgreen)](https://www.python.org/)

Welcome to the **Traditional RAG Foundation Module**. This directory contains the baseline implementation of Retrieval-Augmented Generation (RAG) using **LangChain**, **FAISS**, and **Google Gemini / OpenAI**.

---

## 📌 Quick Resource Hub

| Resource Name | Type | Description | Link / Colab Badge |
| :--- | :--- | :--- | :--- |
| **01: Traditional RAG Notebook** | 📓 Jupyter Notebook | Baseline RAG pipeline with document chunking, FAISS vector indexing, and generation | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AdarshChaudhary03/rag_notebooks/blob/main/traditional_rag/01_traditional_rag.ipynb) |

---

## 🗺️ Traditional RAG Architecture

Traditional RAG combines large language models with external vector search to ground answers in domain documents:

```
[PDF Documents] ──► [Chunking] ──► [Embedding Generator] ──► [FAISS Vector Database]
                                                                     │
[User Query] ──────────────────► [Similarity Search (k=3)] ─────────┴──► [Context + Prompt] ──► [LLM Answer]
```

### Key Steps in Traditional RAG:

1. **Ingestion & Document Loading**: Loading raw PDF files into `Document` objects using `PyPDFLoader`.
2. **Text Chunking**: Splitting text with `RecursiveCharacterTextSplitter` (`chunk_size=600`, `chunk_overlap=150`) to keep context within LLM limits.
3. **Embedding & Vector Store Indexing**: Converting text chunks into float vectors via Google Gemini / OpenAI embeddings and storing them in FAISS.
4. **Similarity Retrieval**: Querying top-$k$ most semantically similar chunks based on cosine / L2 distance.
5. **Prompt Augmentation & Generation**: Injecting retrieved context chunks into a grounded LLM prompt.

---

## 🛠️ Environment Setup & Installation

```bash
pip install -q langchain langchain-community langchain-google-genai faiss-cpu pypdf python-dotenv
```

---
*Maintained by Adarsh Chaudhary — [rag_notebooks GitHub Repository](https://github.com/AdarshChaudhary03/rag_notebooks)*
