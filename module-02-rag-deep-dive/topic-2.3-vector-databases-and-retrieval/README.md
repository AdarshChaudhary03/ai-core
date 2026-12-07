# Topic 2.3 (FDE 8.3) — Vector Databases, Hybrid Search & Contextual Retrieval

> **Module**: Module 02 — RAG Deep Dive (FDE Module 08)  
> **Topic**: 2.3 — Vector Databases, Hybrid Search, Re-Ranking & Contextual Retrieval

---

## 🎯 Curriculum Concepts Covered

- [x] **Vector Database Landscape**: HNSW graph indexing, pgvector in Postgres, Chroma, Pinecone, and Qdrant.
- [x] **Pre-Filtering vs Post-Filtering**: Query metadata scoping (`customer_id`, timestamp partitions).
- [x] **Hybrid Search Architecture**: Combining Dense Semantic Vectors with Sparse BM25 Keyword Search.
- [x] **Reciprocal Rank Fusion (RRF)**: Merging multi-modal ranking lists without score calibration distortion.
- [x] **Cross-Encoder Re-Ranking**: Two-stage retrieval pipelines using BGE-Reranker and Cohere Rerank to drop context noise.
- [x] **Anthropic's Contextual Retrieval**: Eliminating chunk amnesia by prepending global document context summaries.
- [x] **Hierarchical / Parent-Document Retrieval**: Matching small child chunks while injecting full parent sections into prompt context.

---

## 📁 Topic 2.3 Assets

| Asset | Type | Description | Link |
| :--- | :--- | :--- | :--- |
| **Vector DBs & Contextual RAG Deck** | `.pptx` (3 Slides) | Presentation covering Vector DBs, Hybrid Search RRF, Re-Ranking, and Anthropic's Contextual Retrieval | [Day3_Vector_DBs_Hybrid_Search_Contextual_RAG.pptx](file:///Users/adarshchaudhary/Desktop/learning/ai-core/module-02-rag-deep-dive/topic-2.3-vector-databases-and-retrieval/slides/Day3_Vector_DBs_Hybrid_Search_Contextual_RAG.pptx) |
| **RAG Architecture Slide Deck** | `.pptx` (15 Slides) | Detailed architectural flowcharts and vector space diagrams | [RAG_Architecture.pptx](file:///Users/adarshchaudhary/Desktop/learning/ai-core/module-02-rag-deep-dive/topic-2.3-vector-databases-and-retrieval/slides/RAG_Architecture.pptx) |
| **Beyond Vector DBs Deck** | `.pptx` (14 Slides) | Multi-representation indexing and advanced retrieval patterns | [Beyond_Vector_Databases.pptx](file:///Users/adarshchaudhary/Desktop/learning/ai-core/module-02-rag-deep-dive/topic-2.3-vector-databases-and-retrieval/slides/Beyond_Vector_Databases.pptx) |
| **Interactive Vector DBs Lab** | `.ipynb` (24 Cells) | Colab notebook with Chroma DB, LangChain retriever, RRF hybrid fusion, and Anthropic Contextual Retrieval builder | [day3_vector_dbs.ipynb](file:///Users/adarshchaudhary/Desktop/learning/ai-core/module-02-rag-deep-dive/topic-2.3-vector-databases-and-retrieval/notebooks/day3_vector_dbs.ipynb) |
| **Hinglish Teleprompter Script** | Markdown | Teleprompter recording script covering vector search blindspots, RRF fusion, and Contextual Retrieval | [hinglish_teleprompter_script_vector_dbs_hybrid_search.md](file:///Users/adarshchaudhary/Desktop/learning/ai-core/module-02-rag-deep-dive/topic-2.3-vector-databases-and-retrieval/scripts/hinglish_teleprompter_script_vector_dbs_hybrid_search.md) |
| **English Production Script** | Markdown | Instructor reference with YouTube chapters, timestamps, and whiteboard drawings | [youtube_script_vector_dbs_hybrid_search.md](file:///Users/adarshchaudhary/Desktop/learning/ai-core/module-02-rag-deep-dive/topic-2.3-vector-databases-and-retrieval/scripts/youtube_script_vector_dbs_hybrid_search.md) |
| **Code Implementations** | Code | Standalone implementations of Vectorless RAG and Corrective RAG | [code](file:///Users/adarshchaudhary/Desktop/learning/ai-core/module-02-rag-deep-dive/topic-2.3-vector-databases-and-retrieval/code/) |
