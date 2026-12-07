# Topic 6.1: Building Golden Evaluation Sets & Synthetic Data Generation
*(Also referenced as Topic 12.1 in legacy FDE roadmap)*

Solving the enterprise cold-start dilemma by bootstrapping high-fidelity, multi-persona golden test suites using Evol-Instruct, semantic deduplication, and statistical inter-rater agreement.

---

## 🎯 Learning Objectives
1. **The Cold-Start Dilemma**: Understand why enterprise clients lack labeled benchmarks and how to bootstrap suites on Day 1.
2. **Anatomy of a Golden Test Case**: Construct structured test cases with input queries, personas, reference contexts, golden answers, and rubrics.
3. **Evol-Instruct Methodology**: Apply in-breadth persona expansion and in-depth constraint/negative edge-case deepening.
4. **Semantic Deduplication**: Eliminate repetitive synthetic queries using embedding cosine distance thresholds.
5. **Statistical Inter-Rater Reliability**: Calculate Cohen's Kappa ($\kappa$) and Fleiss' Kappa to verify evaluator consensus beyond chance.

---

## 📁 Topic Structure & Resources

```
topic-6.1-building-golden-sets/
├── slides/
│   └── Day1_Golden_Sets_and_Synthetic_Generation.pptx # 16:9 widescreen presentation (3 slides)
├── notebooks/
│   └── day1_golden_sets_synthetic_generation.ipynb    # Hands-on lab: Evol-Instruct, deduplication & Cohen's Kappa
├── scripts/
│   ├── youtube_script_golden_sets.md                  # Comprehensive English production script
│   └── hinglish_teleprompter_script_golden_sets.md    # Spoken Hinglish teleprompter script
└── README.md
```

---

## 🧬 Evol-Instruct Mutation Dimensions

```mermaid
flowchart TD
    Seed["Seed Enterprise Policy Context"]
    
    subgraph InBreadth["In-Breadth Evolution (Diversity)"]
        P1["Persona: Novice Intern"]
        P2["Persona: Angry Customer"]
        P3["Persona: Compliance Auditor"]
    end
    
    subgraph InDepth["In-Depth Evolution (Complexity)"]
        C1["Add Constraints (Layovers, Jurisdictions)"]
        C2["Multi-Hop Deduction"]
        C3["Negative / Out-of-Scope Refusal"]
    end
    
    Seed --> InBreadth
    Seed --> InDepth
    InBreadth --> Dedup["Semantic Embedding Deduplication (Cosine < 0.85)"]
    InDepth --> Dedup
    Dedup --> Golden["Production Golden Test Suite (Balanced Difficulty)"]
```

---

## 🧪 Hands-on Lab Overview (`day1_golden_sets_synthetic_generation.ipynb`)
- **Schema**: `GoldenTestCase` model with difficulty, persona, and evaluation rubric tags.
- **Evol-Instruct Engine**: In-breadth persona mutation and in-depth constraint generation from enterprise policy text.
- **Semantic Deduplication**: Cosine distance filtering to eliminate redundant question clusters.
- **Statistical Quality Gate**: Step-by-step mathematical implementation of Cohen's Kappa ($\kappa$), verifying $\kappa \ge 0.70$ agreement.
