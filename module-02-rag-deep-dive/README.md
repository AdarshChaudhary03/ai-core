# Module 02: RAG Deep Dive (Enterprise Retrieval-Augmented Generation)

Welcome to **Module 02: RAG Deep Dive** of the **Forward Deployed Engineer (AI-Core)** curriculum.

This module provides end-to-end mastery of enterprise knowledge retrieval pipelines, moving from fundamental grounding architectures to multi-vector late interaction, access control, evaluation, and knowledge graph synthesis.

---

## 🗺️ Module Curriculum & Topic Map

```mermaid
flowchart TD
    T21["Topic 2.1: RAG Fundamentals<br/>(Grounding, Citations & Architecture)"]
    T22["Topic 2.2: Chunking, Embeddings & Jina AI<br/>(Jina Reader & ColBERT MaxSim)"]
    T23["Topic 2.3: Vector DBs & Contextual Retrieval<br/>(Hybrid Search, RRF & Contextual RAG)"]
    T24["Topic 2.4: Enterprise & Access-Controlled RAG<br/>(Document ACLs, Pre-Filtering & Multi-Tenancy)"]
    T25["Topic 2.5: RAG Evaluation & GraphRAG<br/>(Ragas Triad, Corrective CRAG & Graph Synthesis)"]
    CAP["Capstone 1: Enterprise Multimodal RAG Assistant"]

    T21 --> T22 --> T23 --> T24 --> T25 --> CAP
```

---

## 📚 Topics Breakdown

### 1. [Topic 2.1: RAG Fundamentals](./topic-2.1-rag-fundamentals)
- **Core Concepts**: Parametric vs non-parametric memory, naive RAG pipeline, grounding, source citations, hallucination suppression.
- **Deliverables**:
  - Presentation: `slides/Day1_RAG_Fundamentals.pptx` (16:9 dark cyan theme)
  - Notebook: `notebooks/day1_rag_fundamentals.ipynb`
  - Scripts: `scripts/youtube_script_rag_fundamentals.md` & `scripts/hinglish_teleprompter_script_rag_fundamentals.md`

### 2. [Topic 2.2: Chunking, Embeddings & Jina AI](./topic-2.2-chunking-and-embeddings)
- **Core Concepts**: Fixed vs semantic chunking, embedding distance math, **Jina Reader (`r.jina.ai`)** web ingestion, and **ColBERT late-interaction (MaxSim)** multi-vector search.
- **Deliverables**:
  - Presentation: `slides/Day2_Chunking_Embeddings_Jina.pptx` (16:9 dark cyan theme)
  - Notebook: `notebooks/day2_chunking_embeddings.ipynb` (Enhanced with Jina scraping & ColBERT MaxSim operator)
  - Scripts: `scripts/youtube_script_chunking_embeddings.md` & `scripts/hinglish_teleprompter_script_chunking_embeddings.md`

### 3. [Topic 2.3: Vector DBs, Hybrid Search & Contextual RAG](./topic-2.3-vector-databases-and-retrieval)
- **Core Concepts**: Vector indexing (HNSW vs IVF), BM25 sparse + dense retrieval, **Reciprocal Rank Fusion (RRF)**, Cross-Encoder Re-Ranking, and **Anthropic Contextual Retrieval** (document-level context prepending).
- **Deliverables**:
  - Presentation: `slides/Day3_Vector_DBs_Hybrid_Search_Contextual_RAG.pptx` (16:9 dark cyan theme)
  - Notebook: `notebooks/day3_vector_dbs.ipynb` (Enhanced with RRF rank fusion & Contextual Retrieval builder)
  - Scripts: `scripts/youtube_script_vector_dbs_hybrid_search.md` & `scripts/hinglish_teleprompter_script_vector_dbs_hybrid_search.md`

### 4. [Topic 2.4: Enterprise & Access-Controlled RAG](./topic-2.4-enterprise-and-access-controlled-rag)
- **Core Concepts**: Zero-trust enterprise security, Document-level ACLs, **Pre-retrieval metadata filtering**, multi-tenant database isolation, prompt injection immunity, and immutable audit logs.
- **Deliverables**:
  - Presentation: `slides/Day4_Enterprise_Access_Controlled_RAG.pptx` (16:9 dark cyan theme)
  - Notebook: `notebooks/day4_enterprise_rag.ipynb` (Hands-on multi-tenant security verification)
  - Scripts: `scripts/youtube_script_enterprise_rag.md` & `scripts/hinglish_teleprompter_script_enterprise_rag.md`

### 5. [Topic 2.5: RAG Evaluation, Self-RAG & GraphRAG](./topic-2.5-rag-evaluation)
- **Core Concepts**: The **Ragas Triad** (Faithfulness, Answer Relevance, Context Precision, Context Recall), **Corrective RAG (CRAG)** retrieval reflection & fallback, and Microsoft **GraphRAG** (Knowledge graph extraction & global community summaries).
- **Deliverables**:
  - Presentation: `slides/Day5_RAG_Eval_SelfRAG_and_GraphRAG.pptx` (16:9 dark cyan theme)
  - Notebook: `notebooks/day5_rag_eval.ipynb` (Hands-on Ragas metrics, CRAG reflection & GraphRAG simulation)
  - Scripts: `scripts/youtube_script_rag_eval_and_graphrag.md` & `scripts/hinglish_teleprompter_script_rag_eval_and_graphrag.md`

### 6. [Capstone 1: Enterprise Multimodal RAG Assistant](./capstone-1-enterprise-multimodal-rag-assistant)
- Production enterprise project integrating multimodal ingestion, hybrid search, and evaluation.
