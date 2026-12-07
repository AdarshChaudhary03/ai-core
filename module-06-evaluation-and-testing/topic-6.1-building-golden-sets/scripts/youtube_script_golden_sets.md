# YouTube Video Script: Building Golden Evaluation Sets & Synthetic Data Generation

**Series**: The Forward Deployed Engineer (AI-Core)  
**Module 06**: Evaluation & Testing for Client-Facing AI  
**Topic 6.1**: Building Golden Sets & Synthetic Generation (Evol-Instruct & Cohen's Kappa)  
**Target Duration**: 14–16 Minutes  

---

## [00:00 - 02:30] The Cold-Start Reality of Enterprise AI
- **Hook**: You arrive on Day 1 at a new enterprise client to deploy their generative AI assistant. You ask the product team: *"Where is your golden evaluation dataset of past customer queries and approved answers?"* And they hand you a spreadsheet with exactly 12 informal bullet points.
- **The Dilemma**: You cannot measure accuracy, latency, or regressions with 12 questions. Manually labeling 500 questions with domain experts takes 4 weeks and costs $20,000.
- **The Modern FDE Solution**: We bootstrap production-grade golden test sets in hours using **Evol-Instruct synthetic generation**, prune duplicates using **semantic clustering**, and statistically validate expert agreement using **Cohen's Kappa**.

---

## [02:30 - 05:45] Anatomy of a Production Golden Test Case
- **Why a "Question & Answer" is Not Enough**:
  - Naive test cases lack context: You need the exact authoritative reference clauses.
  - Persona attribution: Queries from novice interns look completely different from inquiries by regulatory compliance auditors.
  - Difficulty Tiers: Stratifying datasets into 40% Factual Lookup, 40% Multi-hop Reasoning, and 20% Adversarial/Negative out-of-scope probes.
  - Explicit Rubrics: Defining negative constraints and mandatory citation criteria.

---

## [05:45 - 09:30] Synthetic Bootstrapping: The Evol-Instruct Methodology
- **Self-Instruct Foundations**:
  - Ingesting raw enterprise policy manuals, API documentation, or customer handbooks.
- **In-Breadth Evolution (Diversity Expansion)**:
  - Persona mutation: Simulating angry users, junior engineers, compliance auditors.
  - Intent mutation: Transforming lookups into troubleshooting scenarios.
- **In-Depth Evolution (Complexity Deepening)**:
  - Adding constraints: Time limits, layovers, geographic jurisdiction rules.
  - Negative Testing: Prompting the model to ask out-of-scope questions that the AI *must refuse* to answer.

---

## [09:30 - 13:30] Quality Filtering, Deduplication & Cohen's Kappa
- **Semantic Deduplication**:
  - Synthetic generators frequently rephrase the same query 5 times.
  - Using vector embeddings and cosine similarity to discard duplicates above an 0.85 threshold.
- **Statistical Inter-Rater Reliability (Cohen's Kappa $\kappa$)**:
  - Why human consensus cannot be assumed.
  - Math walkthrough: Calculating observed agreement $P_o$ vs chance agreement $P_e$.
  - Target: Achieving $\kappa \ge 0.70$ before signing off on evaluation criteria.

---

## [13:30 - 15:30] Hands-on Lab & Key Takeaways
- Walking through `day1_golden_sets_synthetic_generation.ipynb`:
  - Evolving raw policy text into multi-persona test cases.
  - Running vector deduplication.
  - Calculating Cohen's Kappa on annotator scores.
- Next up: Topic 6.2 Evaluation Methods & Automated Red-Teaming (Promptfoo).
