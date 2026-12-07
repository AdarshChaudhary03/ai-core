# Topic 2.5: RAG Evaluation, Self-RAG & GraphRAG
*(Also referenced as Topic 8.5 in legacy FDE roadmap)*

Moving beyond qualitative vibe-checks to quantitative evaluation frameworks, active self-reflection loops, and holistic knowledge graph synthesis.

---

## 🎯 Learning Objectives
1. **The Ragas Evaluation Triad**: Measure Faithfulness (hallucination rate), Answer Relevance, Context Precision, and Context Recall.
2. **Corrective RAG (CRAG)**: Deploy retrieval confidence graders to trigger dynamic query rewriting and web fallbacks.
3. **Self-RAG Reflection Tokens**: Implement self-correction loops (`[Retrieve]`, `[IsRel]`, `[IsSup]`, `[IsUse]`).
4. **GraphRAG vs Vector RAG**: Contrast pinpoint semantic vector lookup against global thematic synthesis using Knowledge Graphs and community summaries.
5. **CI/CD Regression Testing**: Automate golden evaluation benchmarks on pull requests to ensure chunking and retrieval parameters don't regress.

---

## 📁 Topic Structure & Resources

```
topic-2.5-rag-evaluation/
├── slides/
│   ├── Day5_RAG_Eval_SelfRAG_and_GraphRAG.pptx      # 16:9 widescreen presentation (3 slides)
│   └── Self-RAG.pptx                                # Companion architectural visual deck
├── notebooks/
│   └── day5_rag_eval.ipynb                         # Hands-on zero-cost lab: Ragas metrics, CRAG & GraphRAG
├── scripts/
│   ├── youtube_script_rag_eval_and_graphrag.md     # Production English YouTube script
│   └── hinglish_teleprompter_script_rag_eval_and_graphrag.md # Spoken Hinglish teleprompter script
├── code/
│   ├── app.py
│   ├── evaluator.py
│   ├── evaluation/
│   ├── self_rag/
│   └── vector_db/
└── README.md
```

---

## 📊 RAG Paradigms Compared

| Feature | Vector RAG | Corrective RAG (CRAG) | GraphRAG |
| :--- | :--- | :--- | :--- |
| **Primary Mechanism** | Cosine similarity / HNSW | Retrieval Grader + Query Rewriter | Entity Graph + Leiden Community Detection |
| **Best For** | Pinpoint lookups (*"What is the policy?"*) | Ambiguous queries requiring self-healing | Global synthesis (*"What are all recurring failure modes?"*) |
| **Latency** | Low (50-200ms) | Medium (300-800ms) | Low query latency (batch pre-computed summaries) |
| **Indexing Cost** | Low | Low | Moderate (LLM entity-relationship extraction) |

---

## 🧪 Hands-on Lab Overview (`day5_rag_eval.ipynb`)
- **Part 1**: Automated Ragas metrics (Faithfulness claim verification, Answer Relevance overlap, Context Precision rank discounting).
- **Part 2**: Corrective RAG pipeline demonstrating active query rewriting upon ambiguous retrieval confidence.
- **Part 3**: Entity-Relationship Knowledge Graph extraction and global community summary Map-Reduce synthesis vs vector search.
- **Zero Cost**: Works offline or with local Python dependencies without paid API keys.
