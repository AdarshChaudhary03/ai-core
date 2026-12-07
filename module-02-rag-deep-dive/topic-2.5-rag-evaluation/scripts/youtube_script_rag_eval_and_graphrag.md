# YouTube Video Script: RAG Evaluation, Self-RAG & GraphRAG

**Series**: The Forward Deployed Engineer (AI-Core)  
**Module 02**: RAG Deep Dive  
**Topic 2.5**: RAG Evaluation (Ragas Triad), Corrective Self-RAG (CRAG) & GraphRAG  
**Target Duration**: 15–18 Minutes  

---

## [00:00 - 02:30] Why Vibe-Checking RAG Will Get You Fired
- **Hook**: When deploying RAG into production, asking 5 sample questions and saying *"looks good to me"* is a recipe for disaster. What happens when your model hallucinated in 4% of customer service answers? Or when rank-1 chunks are noise and the real answer is hidden at rank-7?
- **The Solution**: Production RAG requires mathematical, repeatable evaluation. Today we break down the **Ragas Evaluation Triad**, how **Corrective RAG (CRAG)** catches and heals retrieval errors in real time, and why Microsoft **GraphRAG** solves the massive blindspot that traditional vector search completely fails at.

---

## [02:30 - 06:15] Part 1: The Ragas Evaluation Triad
- **The 4 Key Metrics**:
  1. **Faithfulness (Hallucination Detector)**: Do all claims in the output strictly derive from the retrieved context? If the context says *"warranty is 1 year"* and LLM outputs *"warranty is 2 years"*, faithfulness score drops to zero.
  2. **Answer Relevance**: Did the model actually answer the user's inquiry, or did it dodge the question?
  3. **Context Precision**: Signal-to-noise ratio: Are the critical chunks placed at rank 1 and 2, or buried beneath irrelevant fluff?
  4. **Context Recall**: Did our retrieval engine fetch all facts required to construct the ground-truth answer?
- **CI/CD Integration**: Running automated golden test suites on every pull request to guard against chunking/embedding regressions.

---

## [06:15 - 10:00] Part 2: Corrective RAG (CRAG) & Self-RAG
- **The Self-Reflection Loop**:
  - Instead of blindly piping retrieved chunks to the LLM, CRAG runs a **Retrieval Grader**.
  - **Correct / Relevant**: Chunks pass through context refinement and answer generation proceeds.
  - **Ambiguous / Irrelevant**: The agent automatically triggers a **Query Rewriter** or executes a real-time web search fallback (Tavily / Google Search).
  - Demonstrating how reflection prevents hallucinating when internal docs lack the answer.

---

## [10:00 - 14:30] Part 3: GraphRAG vs Vector RAG (The Global Query Blindspot)
- **The Vector RAG Blindspot**:
  - Pinpoint search: *"What is the database used by Team Alpha?"* -> Vector similarity easily finds the exact chunk.
  - Global query: *"What are the top 5 recurring systemic bottlenecks across all engineering post-mortems in 2024?"* -> Vector search fails miserably! Why? Because no single chunk describes all bottlenecks; the insights are scattered across 500 documents.
- **How Microsoft GraphRAG Solves This**:
  - Entity & Relationship Extraction: Converting raw documents into a knowledge graph.
  - Hierarchical Leiden Community Detection: Clustering related services and failure modes into communities.
  - Pre-generating Community Summaries: LLM pre-summarizes each community at multiple levels.
  - Map-Reduce Global Synthesis: Global queries are answered by summarizing across community summaries simultaneously!

---

## [14:30 - 16:30] Hands-on Lab & Recap
- Walking through `day5_rag_eval.ipynb`:
  - Calculating Faithfulness and Context Precision on grounded vs hallucinating outputs.
  - Observing CRAG query rewriting in action.
  - Executing a GraphRAG global community synthesis query and comparing the answer against vector retrieval.
- Wrap-up of Module 02: We have conquered the complete spectrum from chunking and embeddings to vector databases, access-controlled security, evaluation, and GraphRAG.
