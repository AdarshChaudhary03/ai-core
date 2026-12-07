# 🎥 YouTube Video Chatbot using RAG & Google Gemini

[![GitHub Repository](https://img.shields.io/badge/GitHub-rag__notebooks-blue?logo=github)](https://github.com/AdarshChaudhary03/rag_notebooks)
[![LangChain](https://img.shields.io/badge/Framework-LangChain-green)](https://www.langchain.com/)
[![Google Gemini](https://img.shields.io/badge/LLM-Google%20Gemini%202.5-green)](https://ai.google.dev/)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-brightgreen)](https://www.python.org/)

Welcome to the **YouTube Video Chatbot Module**. This directory contains a full end-to-end implementation for building an interactive conversational AI assistant over any YouTube video using **YouTube Captions/Transcripts**, **FAISS Vector Store**, **LangChain LCEL Chains**, and **Google Gemini**.

---

## 📌 Quick Resource Hub

| Resource Name | Type | Description | Link / Colab Badge |
| :--- | :--- | :--- | :--- |
| **YouTube Video Chatbot Notebook** | 📓 Jupyter Notebook | Complete video transcript RAG chatbot pipeline with interactive Q&A | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AdarshChaudhary03/rag_notebooks/blob/main/youtube_chatbot_rag/youtube_rag.ipynb) |
| **AWS RAG Deployment Playbook** | 📖 Comprehensive Playbook | Step-by-step guide to build & deploy YouTube RAG on AWS (S3, SQS, Lambda, Bedrock, OpenSearch, Streamlit, Terraform) | [AWS Playbook](file:///Users/adarshchaudhary/Desktop/learning/rag_notebooks/youtube_chatbot_rag/AWS_YOUTUBE_RAG_PLAYBOOK.md) |

---

## 🗺️ YouTube RAG Architecture Pipeline

```
[YouTube Video ID] ──► [youtube_transcript_api] ──► [Full Video Transcript]
                                                              │
                                                     [Recursive Splitting]
                                                              │
                                                     [FAISS Vector Store]
                                                              │
[User Question] ──────────────────────────────────────────────┴──► [LCEL RAG Chain] ──► [Timestamped Video Answer]
```

### Key Workflow Highlights:

1. **Automatic Transcript Ingestion**: Extracting captions directly via `youtube_transcript_api`.
2. **Context-Aware Chunking**: Splitting transcript text into overlapping passages with `RecursiveCharacterTextSplitter`.
3. **FAISS Vector Store Indexing**: Converting transcript chunks into dense vector embeddings (`models/gemini-embedding-001`).
4. **LCEL RAG Pipeline**: Declaratively chaining Retriever $\rightarrow$ Prompt Template $\rightarrow$ Gemini LLM (`gemini-2.5-flash`).
5. **Interactive Video Q&A**: Asking targeted questions and getting precise, transcript-grounded answers.

---

## 🛠️ Environment Setup & Installation

```bash
pip install -q youtube-transcript-api langchain langchain-community langchain-google-genai faiss-cpu python-dotenv
```

---
*Maintained by Adarsh Chaudhary — [rag_notebooks GitHub Repository](https://github.com/AdarshChaudhary03/rag_notebooks)*
