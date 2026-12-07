# 🧠 Self-Reflective RAG (Self-RAG) — System Architecture & Masterclass

[![GitHub Repository](https://img.shields.io/badge/GitHub-rag__notebooks-blue?logo=github)](https://github.com/AdarshChaudhary03/rag_notebooks)
[![LangGraph](https://img.shields.io/badge/Orchestration-LangGraph-orange)](https://github.com/langchain-ai/langgraph)
[![Google Gemini](https://img.shields.io/badge/LLM-Google%20Gemini%202.5-green)](https://ai.google.dev/)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-brightgreen)](https://www.python.org/)

Welcome to the **Self-Reflective Retrieval-Augmented Generation (Self-RAG) Masterclass**. This directory contains the complete technical architecture specification, high-resolution workflow diagram, presentation slides, and a step-by-step 4-part notebook curriculum implementing **Self-RAG** based on the landmark research paper (*Asai et al., 2023*).

---

## 📌 Executive Summary & Quick Resource Hub

| Resource Name | Type | Description | Link / Colab Badge |
| :--- | :--- | :--- | :--- |
| **Self-RAG Architecture Diagram** | 🖼️ System Diagram | High-resolution LangGraph state machine flowchart | [View Diagram](self_rag_architecture.png) |
| **Self-RAG Architecture Spec** | 📄 Technical Spec | Detailed technical blueprint and node specifications | [View Architecture Spec](self-rag-architecture.md) |
| **Self-RAG Presentation Slides** | 📊 Slide Deck | PowerPoint presentation covering Self-RAG principles | [View Slides (`Self-RAG.pptx`)](Self-RAG.pptx) |
| **01: Adaptive Retrieval & Relevance** | 📓 Notebook 1 | Routing decisions (`[Retrieve]`) & document relevance filtering (`[IsREL]`) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/17mCbnIIt8PZVdO4k_lH3TVMzHZWqfKJa?usp=sharing) |
| **02: Grounding & Factuality Check** | 📓 Notebook 2 | Hallucination auditing (`[IsSUP]`) & self-correction answer revision | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/18xOw6Kj3SvKfA0JQhkAU7sDLg-oe0Elu?usp=sharing) |
| **03: Usefulness & Query Rewriting** | 📓 Notebook 3 | Semantic satisfaction (`[IsUSE]`) & vector query optimization | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1TncAvcBhr2YqRVh1YmJJIy2WB-OBxRTv?usp=sharing) |
| **04: Complete Self-RAG System** | 📓 Notebook 4 | Production-ready end-to-end LangGraph state machine | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1cFenkCJQowGUumKxm0wgEnWXRSR-0bYy?usp=sharing) |

---

## 🗺️ Self-RAG System Architecture

Self-RAG addresses the fundamental flaws of traditional RAG (indiscriminate retrieval, blind trust in retrieved documents, and lack of self-verification) by modeling retrieval and generation as a **deterministic, self-reflective state machine**:

![Self-RAG Architecture](self_rag_architecture.png)

```
                       [User Question]
                              │
                    ┌─────────▼─────────┐
                    │  Decide Retrieval │
                    └─────────┬─────────┘
                              │
                    (Is Retrieval Needed?)
                     /                 \
                 [No]                   [Yes]
                   /                     \
        ┌─────────▼──────────┐     ┌──────▼──────┐
        │ Direct Generation  │     │   Retrieve  │
        └─────────┬──────────┘     └──────┬──────┘
                  │                       │
                  │              ┌────────▼────────┐
                  │              │ Relevance Filter│◄────────────────────────┐
                  │              └────────┬────────┘                         │
                  │                       │                                  │
                  │              (Any Relevant Docs?)                        │
                  │               /                \                         │
                  │            [No]                [Yes]                     │
                  │             /                    \                       │
                  │    ┌───────▼───────┐     ┌───────▼───────┐               │
                  │    │  No Relevant  │     │ Generate from │               │
                  │    │  Docs Node    │     │    Context    │               │
                  │    └───────┬───────┘     └───────┬───────┘               │
                  │            │                     │                       │
                  │            │             ┌───────▼───────┐               │
                  │            │             │  Is Supported │◄────────┐     │
                  │            │             │ (Factuality)  │         │     │
                  │            │             └───────┬───────┘         │     │
                  │            │                     │                 │     │
                  │            │             (Grounding State)         │     │
                  │            │             /       │        \        │     │
                  │            │      [Full]     [Partial]     [None]  │     │
                  │            │       /             │            \    │     │
                  │            │      │       ┌──────▼────────┐   ┌────┴──┐  │
                  │            │      │       │ Revise Answer │   │Max    │  │
                  │            │      │       └──────┬────────┘   │Retries│  │
                  │            │      │              │            │Hit?   │  │
                  │            │      │              └────────────┼───┬───┘  │
                  │            │      │                           │   │[Yes] │
                  │            │      │                          [No] │      │
                  │            │      │                               │      │
                  │            │      └──────────────┬────────────────┼──────┼─┐
                  │            │                     │                │      │ │
                  │            │             ┌───────▼───────┐        │      │ │
                  │            │             │    Is Useful  │        │      │ │
                  │            │             │ (Satisfaction)│        │      │ │
                  │            │             └───────┬───────┘        │      │ │
                  │            │                     │                │      │ │
                  │            │              (Is Useful?)            │      │ │
                  │            │              /         \             │      │ │
                  │            │          [Yes]         [No]          │      │ │
                  │            │           /               \          │      │ │
                  │            │          │         ┌───────▼───────┐ │      │ │
                  │            │          │         │ Rewrite Query │ │      │ │
                  │            │          │         └───────┬───────┘ │      │ │
                  │            │          │                 │         │      │ │
                  │            │          │         (Max Rewrite    │ │      │ │
                  │            │          │          Tries Hit?)    │ │      │ │
                  │            │          │          /         \    │ │      │ │
                  │            │          │       [No]         [Yes]│ │      │ │
                  │            │          │       /               \ │ │      │ │
                  │            │          │      └─────────────────┼┼─┼──────┼─┐
                  │            │          │                        ││ │      │
                  │            │          │                        └┼─┼──────┘
                  │            │          │                         │ │
                  │            └──────────┼───────────┐             │ │
                  │                       │           │             │ │
                  ▼                       ▼           ▼             ▼ ▼
               [ END ] ◄───────────────[ END ] ◄───[ END ] ◄─────[ END ]
            (General Ans)          (Final Ans)  (No Ans Found)  (Fallback)
```

### The 4 Reflection Tokens of Self-RAG

1. **`[Retrieve]` (Adaptive Retrieval)**: Determines if external knowledge is required to answer the query, skipping vector retrieval for simple conversational queries.
2. **`[IsREL]` (Document Relevance)**: Evaluates retrieved document chunks to filter out noise before context synthesis.
3. **`[IsSUP]` (Grounding / Factuality Check)**: Audits draft answers for hallucinations (`fully_supported`, `partially_supported`, `not_supported`), triggering an answer revision loop if necessary.
4. **`[IsUSE]` (Semantic Usefulness)**: Evaluates user satisfaction (`useful` vs. `not_useful`), triggering query rewriting if initial retrieval fails to answer the question.

---

## 📊 Traditional RAG vs. Corrective RAG (CRAG) vs. Self-RAG

| Feature / Dimension | Traditional RAG | Corrective RAG (CRAG) | Self-RAG (Self-Reflective) |
| :--- | :--- | :--- | :--- |
| **Retrieval Trigger** | Always (Blind retrieval) | Always (Blind retrieval) | **Adaptive (`[Retrieve]`)** |
| **Relevance Evaluation** | ❌ None | ✅ Structured Grade | ✅ Document Filter (`[IsREL]`) |
| **Hallucination Detection** | ❌ None | ❌ None | ✅ Grounding Check (`[IsSUP]`) |
| **Self-Correction** | ❌ None | ✅ Web Search Fallback | ✅ Answer Revision Loop |
| **Semantic Satisfaction** | ❌ None | ❌ None | ✅ Usefulness Grade (`[IsUSE]`) |
| **Query Optimization** | Static | Simple Rewriter | ✅ Bounded Query Rewriter Loop |

---

## 📚 Modular Step-by-Step Curriculum

### 1️⃣ [01_adaptive_retrieval_and_relevance.ipynb](01_adaptive_retrieval_and_relevance.ipynb) — Adaptive Retrieval & Relevance Filtering
- **Goal**: Master query routing (`[Retrieve]`) and document noise filtering (`[IsREL]`).
- **Key Nodes**: `decide_retrieval` (`ShouldRetrieveSchema`), `filter_relevance` (`IsRelevantSchema`).
- **Colab Link**: [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AdarshChaudhary03/rag_notebooks/blob/main/self_rag/01_adaptive_retrieval_and_relevance.ipynb)

---

### 2️⃣ [02_grounding_factuality_check.ipynb](02_grounding_factuality_check.ipynb) — Grounding Evaluation & Answer Revision
- **Goal**: Detect hallucinations and execute self-corrective answer revisions.
- **Key Nodes**: `check_grounding` (`IsSupportedSchema`), `revise_answer`.
- **Colab Link**: [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AdarshChaudhary03/rag_notebooks/blob/main/self_rag/02_grounding_factuality_check.ipynb)

---

### 3️⃣ [03_usefulness_and_query_rewriting.ipynb](03_usefulness_and_query_rewriting.ipynb) — Usefulness Evaluation & Query Optimization
- **Goal**: Grade user satisfaction (`[IsUSE]`) and optimize failed retrieval queries.
- **Key Nodes**: `check_usefulness` (`IsUsefulSchema`), `rewrite_query`.
- **Colab Link**: [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AdarshChaudhary03/rag_notebooks/blob/main/self_rag/03_usefulness_and_query_rewriting.ipynb)

---

### 4️⃣ [04_complete_self_rag_system.ipynb](04_complete_self_rag_system.ipynb) — Complete Master Self-RAG System
- **Goal**: Build the full production **LangGraph State Machine** unifying all reflection tokens, conditional edges, and retry bounds.
- **Key Components**: Complete `GraphState` schema, 9 core nodes, full test suite across 4 real-world query scenarios.
- **Colab Link**: [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AdarshChaudhary03/rag_notebooks/blob/main/self_rag/04_complete_self_rag_system.ipynb)

---

## 🛠️ Environment Setup & Prerequisites

### 1. Install Dependencies
```bash
pip install -q \
    langchain \
    langchain-community \
    langchain-google-genai \
    langgraph \
    faiss-cpu \
    pydantic \
    python-dotenv
```

### 2. Configure API Key
Create a `.env` file in `self_rag/`:
```bash
GOOGLE_API_KEY=your_google_gemini_api_key_here
```

---

## 📜 Citation

```bibtex
@article{asai2023selfrag,
  title={Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection},
  author={Asai, Akari and Sewon, Min and Zettlemoyer, Luke and Hajishirzi, Hannaneh},
  journal={arXiv preprint arXiv:2310.11511},
  year={2023}
}
```

---
*Maintained by Adarsh Chaudhary — [rag_notebooks GitHub Repository](https://github.com/AdarshChaudhary03/rag_notebooks)*
