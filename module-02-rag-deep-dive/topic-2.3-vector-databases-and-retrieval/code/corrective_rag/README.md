# 🧠 Corrective RAG (CRAG) — Masterclass & System Guide

[![GitHub Repository](https://img.shields.io/badge/GitHub-rag__notebooks-blue?logo=github)](https://github.com/AdarshChaudhary03/rag_notebooks)
[![LangGraph](https://img.shields.io/badge/Orchestration-LangGraph-orange)](https://github.com/langchain-ai/langgraph)
[![Google Gemini](https://img.shields.io/badge/LLM-Google%20Gemini%202.5-green)](https://ai.google.dev/)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-brightgreen)](https://www.python.org/)

Welcome to the **definitive guide for Corrective RAG (CRAG)**. This repository hosts a production-grade, step-by-step guide implementing **Corrective Retrieval-Augmented Generation (CRAG)** based on the landmark paper by *Yan et al. (2024)*.

---

## 📌 Executive Summary & Quick Resource Hub

This curriculum takes you from basic RAG foundations to a production-ready **LangGraph State Machine** capable of evaluating document relevance, stripping noise at the sentence level, performing fallback web searches, and dynamically fusing hybrid knowledge ($k_{\text{in}} + k_{\text{ex}}$).

| Resource Name | Type | Description | Direct Link / Colab Badge |
| :--- | :--- | :--- | :--- |
| **RAG Architecture Slides** | 📊 Presentation Slide Deck | Comprehensive PowerPoint presentation covering CRAG architecture | [View Slides (`RAG_Architecture.pptx`)](RAG_Architecture.pptx) |
| **01: Traditional RAG** | 📓 Notebook 1 | RAG baseline pipeline using FAISS vector store & Google Gemini | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1SDx2j_fGCxjK9xKrMmiDUZhr3ahzx7uk?usp=sharing) |
| **02: Retrieval Evaluator** | 📓 Notebook 2 | Grading retrieval confidence & Pydantic structured decision branching | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1QOkom5xZmWJFHsAFsKnmNb3dLvqedvpc?usp=sharing) |
| **03: Knowledge Refinement ($k_{\text{in}}$)** | 📓 Notebook 3 | Chunk deconstruction, fine-grained sentence filtering & recomposition | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/15p0Ych0M_AHB4PjNmYSPMphKVKjgySLg?usp=sharing) |
| **04: Knowledge Searching ($k_{\text{ex}}$)** | 📓 Notebook 4 | Query rewriting, dynamic Tavily/DuckDuckGo web search fallback | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1lbebDaNN1uAwtYgQNgl8M1e__wO7T7hs?usp=sharing) |
| **05: Ambiguous Hybrid Fusion** | 📓 Notebook 5 | Fusing internal ($k_{\text{in}}$) and external ($k_{\text{ex}}$) knowledge | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1azkdTszpi0yQHjGwtwpbDveZPexIkrdP?usp=sharing) |
| **06: Complete CRAG Master Pipeline** | 📓 Notebook 6 | End-to-end production LangGraph state machine with all branches | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1_QBF7zD8Plk1sWWULtDqqTgRvfDniILm?usp=sharing) |

---

## 🗺️ Corrective RAG (CRAG) Architecture

Traditional RAG suffers from a fundamental flaw: **it blindly trusts retrieved documents**. If retrieval fetches irrelevant, noisy, or outdated information, the LLM hallucinates or generates incorrect responses. 

Corrective RAG introduces a **self-reflective lightweight Retrieval Evaluator** and a **dynamic state machine** that evaluates confidence before generation, routing queries across three strategic branches:

![CRAG Architecture](crag_architecture.png)

### The Core Architectural Workflow

1. **Vector Retrieval**: User query $x$ retrieves context documents $D = \{d_1, d_2, \dots, d_k\}$ from FAISS / Vector Store.
2. **Retrieval Evaluation**: A structured evaluator grades the relevance of retrieved documents, assigning a confidence score $s \in [0, 1]$.
3. **Confidence Routing & Action Decision**:
   - **CORRECT ($s \ge \theta_{\text{upper}}$)**: Internal documents are relevant. Execute **Knowledge Refinement** to strip noise at the sentence level and construct refined internal knowledge $k_{\text{in}}$.
   - **INCORRECT ($s < \theta_{\text{lower}}$)**: Internal documents are irrelevant or out-of-domain. Trigger **Knowledge Searching**: rewrite the query into an optimized web query $q'$ and fetch real-time external knowledge $k_{\text{ex}}$ via search tools (Tavily / DuckDuckGo).
   - **AMBIGUOUS ($\theta_{\text{lower}} \le s < \theta_{\text{upper}}$)**: Retrieval is uncertain or incomplete. Execute **Hybrid Knowledge Fusion**: combine refined internal context ($k_{\text{in}}$) with external search context ($k_{\text{ex}}$) to build $k_{\text{hybrid}} = k_{\text{in}} + k_{\text{ex}}$.
4. **Constrained Generation**: The LLM synthesizes the final response strictly conditioned on the corrected knowledge ($k_{\text{in}}$, $k_{\text{ex}}$, or $k_{\text{hybrid}}$).

---

## 📊 Traditional RAG vs. Naive Web RAG vs. Corrective RAG (CRAG)

| Metric / Feature | Traditional RAG | Naive Web Search RAG | Corrective RAG (CRAG) |
| :--- | :--- | :--- | :--- |
| **Retrieval Evaluation** | ❌ Blind trust (No grading) | ❌ None | ✅ Structured Lightweight Evaluator |
| **Handling Irrelevant Chunks** | ⚠️ Feeds noise into LLM | ⚠️ Feeds web noise into LLM | ✅ Fine-grained Sentence Decomposition |
| **Out-of-Domain / Fact Gap** | 🔴 Hallucinates or fails | 🟠 Expensive search on every query | ✅ Dynamic Fallback Web Search ($k_{\text{ex}}$) |
| **Ambiguous / Partial Data** | 🟡 Partial answer with noise | 🟡 Ignores internal knowledge | ✅ Hybrid Knowledge Fusion ($k_{\text{in}} + k_{\text{ex}}$) |
| **Granularity** | Block document chunks | Block web snippets | Sentence-strip filtering ($k_{\text{in}}$) |
| **Orchestration** | Linear pipeline | Linear chain | State Machine (LangGraph) |

---

## 🛠️ Environment Setup & Installation

### 1. Prerequisites
- Python `3.10+`
- Virtual Environment (recommended)

### 2. Install Dependencies
```bash
pip install -q \
    langchain \
    langchain-community \
    langchain-google-genai \
    langgraph \
    faiss-cpu \
    pydantic \
    tavily-python \
    duckduckgo-search \
    python-dotenv
```

### 3. API Keys Configuration
Create a `.env` file in `corrective_rag/` (see [.env.example](.env.example)):

```bash
# Google Gemini API Key (Required for LLM & Embeddings)
GOOGLE_API_KEY=your_google_gemini_api_key_here

# Tavily Search API Key (Required for Web Search fallback)
TAVILY_API_KEY=your_tavily_api_key_here

# Optional Alternative Models
GROQ_API_KEY=your_groq_api_key_here
OPENAI_API_KEY=your_openai_api_key_here
```

---
## 🏆 Production Best Practices & Guidance

1. **Threshold Tuning**:
   - If your vector store embeddings are very dense (e.g. `gemini-embedding-001`), set $\theta_{\text{upper}} = 0.7$ and $\theta_{\text{lower}} = 0.3$.
   - For domain-specific medical/legal RAG, increase $\theta_{\text{upper}}$ to $0.85$ to force web-verification on borderline cases.
2. **Search Provider Resilience**:
   - Always implement a secondary fallback search tool (e.g., DuckDuckGo) in case primary search APIs (Tavily/SerpAPI) hit rate limits or return 429 status codes.
3. **Sentence Refinement Granularity**:
   - Do not split chunks into individual words or characters. Sentence-level tokenization (`re.split(r'(?<=[.!?]) +', text)`) balances context retention and noise reduction.

---

## 📜 Citation & References

If you use this curriculum or codebase in your research or production projects, please credit the CRAG research paper:

```bibtex
@article{yan2024corrective,
  title={Corrective Retrieval-Augmented Generation},
  author={Yan, Shi-Qi and Gu, Jia-Chen and Zhu, Yunfan and Ling, Zhen-Hua},
  journal={arXiv preprint arXiv:2401.15884},
  year={2024}
}
```

---
*Maintained by Adarsh Chaudhary — [rag_notebooks GitHub Repository](https://github.com/AdarshChaudhary03/rag_notebooks)*
