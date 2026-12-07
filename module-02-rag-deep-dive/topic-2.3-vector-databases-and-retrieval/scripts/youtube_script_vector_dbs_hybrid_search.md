# 🎬 YouTube Recording Script: Vector Databases, Hybrid Search & Contextual RAG (Topic 2.3 / FDE 8.3)

> **Episode ID**: `EP-02.3.1`  
> **Module**: Module 02 — RAG Deep Dive (FDE Module 08)  
> **Topic**: 2.3 — Vector Databases, Hybrid Search & Contextual Retrieval  
> **Target Audience**: Software Engineers, AI Engineers, Forward Deployed Engineers (FDEs)  
> **Estimated Duration**: 22–27 minutes  
> **Source Deck Reference**: `Day3_Vector_DBs_Hybrid_Search_Contextual_RAG.pptx` (Slides 1–3)  
> **Primary Scenes**:  
> - `Scene 1`: Talking Head + Slide Deck  
> - `Scene 2`: iPad Canvas (RRF Fusion Pipeline & Chunk Prepending)  
> - `Scene 3`: Colab Notebook (`day3_vector_dbs.ipynb`)

---

## ⏱️ Video Chapters & Timestamps

```markdown
00:00 - The Cold Open: Why Pure Vector Search Fails on Production Technical Queries
01:30 - Vector DB Architecture: HNSW Graphs & pgvector in Postgres
04:45 - The Hybrid Search Solution: Dense Semantic Vectors + Sparse BM25
08:15 - Reciprocal Rank Fusion (RRF): How to Fairly Merge Different Search Scores
12:00 - Cross-Encoder Re-Ranking: Slashing Context Noise by 70%
15:30 - Anthropic's Contextual Retrieval: Solving Chunk Amnesia with Prepending
19:00 - Hierarchical / Parent-Document Retrieval Architecture
22:30 - Hands-on Lab & Key Takeaways
```

---

## 🎥 Recording Script Summary

### 1. The Hook: The Keyword Blindspot of Vector Search
- Why queries with exact part numbers, model IDs, or error codes fail with pure cosine similarity.
- Today we build **Hybrid Search (Dense + BM25)**, fuse scores with **RRF**, re-rank with **Cross-Encoders**, and implement **Anthropic's Contextual Retrieval**.

### 2. Reciprocal Rank Fusion & Cross-Encoders
- Fusing ranking positions instead of raw scores avoids calibration drift between BM25 and cosine distance.
- Two-stage retrieval: Fast bi-encoder fetches top 25 candidates, Cross-Encoder re-ranks down to the pristine top 3.

### 3. Contextual Retrieval (Anthropic)
- Chunks taken out of context lack global document references. Prepending a 50-word summary before embedding reduces retrieval failures by up to 49%.
