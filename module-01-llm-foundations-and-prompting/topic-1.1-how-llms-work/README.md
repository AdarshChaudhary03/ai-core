# Topic 1.1 (FDE 7.1) — How LLMs Work (Practitioner Level)

> **Module**: Module 01 — LLM Foundations & Production Prompting (FDE Module 07)  
> **Topic**: 1.1 — How LLMs Work Under the Hood

---

## 🎯 Curriculum Concepts Covered

- [x] **Tokens & Tokenization (BPE)**: Sub-word tokenization math, vocabulary indices, context window budgets, and token billing models.
- [x] **Vector Embeddings**: Dense geometric representations, semantic proximity, and dimensional projections.
- [x] **Next-Token Prediction & Temperature**: Probability distributions, greedy vs stochastic sampling, and temperature effects on deterministic outputs.
- [x] **Inference Hardware Mechanics**: The Prefill phase (parallel compute-bound TTFT) vs. Decode phase (sequential memory-bound ITL).
- [x] **The KV Cache & Memory Bottleneck**: High-bandwidth memory consumption formulas ($2 \times 2 \times \text{layers} \times \text{heads} \times \text{dim} \times \text{seq}$) and PagedAttention in vLLM.
- [x] **Inference Acceleration**: Speculative decoding (draft model verification) and Prefix / Prompt Caching (50%–80% cost and latency reductions).
- [x] **Token Economics & Jevons Paradox**: The 100x cost drop in token pricing ($30/M to $0.15/M) and why collapsing prices unlock multi-agent reasoning loops.
- [x] **Statelessness & Context Management**: The stateless nature of LLM APIs and building resilient conversation managers.
- [x] **Open-Source vs. Proprietary Models**: Privacy, sovereignty, latency, and hosting trade-offs (Llama 3 vs. GPT-4o / Gemini).
- [x] **Responsible AI & Hallucinations**: Mitigation strategies, grounding, guardrails, and human-in-the-loop gates.

---

## 📁 Topic 1.1 Assets

| Asset | Type | Description | Link |
| :--- | :--- | :--- | :--- |
| **Presentation Deck** | `.pptx` (23 Slides) | Full widescreen presentation covering GenAI fundamentals, KV cache, vLLM, prefix caching, and Jevons Paradox | [Day_1_2_GenAI_Fundamentals.pptx](file:///Users/adarshchaudhary/Desktop/learning/ai-core/module-01-llm-foundations-and-prompting/topic-1.1-how-llms-work/slides/Day_1_2_GenAI_Fundamentals.pptx) |
| **Interactive Jupyter Lab** | `.ipynb` (28 Cells) | Colab-ready notebook with tokenization, streaming TTFT/ITL measurement, KV cache math, prefix caching ROI, and Jevons Paradox simulation | [1-fundamentals.ipynb](file:///Users/adarshchaudhary/Desktop/learning/ai-core/module-01-llm-foundations-and-prompting/topic-1.1-how-llms-work/notebooks/day-1/1-fundamentals.ipynb) |
| **Hinglish Teleprompter Script** | Markdown | Pure conversational Hinglish dialogue formatted for teleprompter glass with visual cues | [hinglish_teleprompter_script_how_llms_work.md](file:///Users/adarshchaudhary/Desktop/learning/ai-core/module-01-llm-foundations-and-prompting/topic-1.1-how-llms-work/scripts/hinglish_teleprompter_script_how_llms_work.md) |
| **English Production Script** | Markdown | Comprehensive instructor recording guide with timestamps, OBS scenes, and YouTube chapters | [youtube_script_how_llms_work.md](file:///Users/adarshchaudhary/Desktop/learning/ai-core/module-01-llm-foundations-and-prompting/topic-1.1-how-llms-work/scripts/youtube_script_how_llms_work.md) |
