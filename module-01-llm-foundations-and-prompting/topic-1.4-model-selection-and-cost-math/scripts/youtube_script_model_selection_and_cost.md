# 🎬 YouTube Recording Script: Model Selection, Reasoning Models & Cost Math (Topic 1.4 / FDE 7.4)

> **Episode ID**: `EP-01.4.1`  
> **Module**: Module 01 — LLM Foundations & Production Prompting (FDE Module 07)  
> **Topic**: 1.4 — Model Selection, SLMs vs LLMs & Production Cost Math  
> **Target Audience**: Software Engineers, AI Engineers, Forward Deployed Engineers (FDEs)  
> **Estimated Duration**: 20–25 minutes  
> **Source Deck Reference**: `Day6_LLMs_vs_SLMs.pptx` (Slides 1–14)  
> **Primary Scenes**:  
> - `Scene 1`: Talking Head + Slide Deck  
> - `Scene 2`: iPad Canvas (3D Tradeoff Matrix)  
> - `Scene 3`: Colab Notebook (`1-llms-vs-slms-model-selection-and-cost-math.ipynb`) & Gradio App

---

## ⏱️ Video Chapters & Timestamps

```markdown
00:00 - The Cold Open: Why Defaulting to GPT-4 Will Bankrupt Your Project
01:30 - The 3D Decision Matrix: Latency vs. Quality vs. Cost
04:15 - Small Language Models (SLMs): Why Phi-4 & Llama 3.2 Win at the Edge
08:00 - The Reasoning Frontier: DeepSeek R1 & OpenAI o1 Test-Time Compute
12:15 - The Financial Tradeoff: Calculating Hidden Thinking Tokens
15:45 - Production Cost Math: Simulating 100k Queries/Day Across Tiers
19:00 - Know vs. Behave: When Retrieval Beats Fine-Tuning
22:00 - Full Gradio Demo & Architectural Summary
```

---

## 🎥 Recording Script Summary

### 1. The Hook: The Model Selection Trap
- Many developers pick the biggest frontier model on Day 1. But at 100,000 queries/day, an unoptimized GPT-4o architecture costs over $25,000/month.
- Forward Deployed Engineers choose models using a disciplined **3D Decision Matrix**: Latency (TTFT), Quality (Benchmarks), and Cost ($/1M tokens).

### 2. Small Language Models (SLMs)
- Microsoft Phi-4 (14B), Llama 3.2 (1B/3B), Mistral NeMo.
- Running models locally via Ollama with fixed hardware costs, sub-50ms latency, and 100% data sovereignty.

### 3. Reasoning Models & Test-Time Compute (DeepSeek R1 & o1)
- What is test-time compute? Shifting from pre-training compute to inference reasoning traces (`<think> ... </think>`).
- When to use reasoning models: complex logic, multi-step math, formal software verification.
- When to avoid reasoning models: standard chat, classification, extraction, RAG summarization (too slow, thinking tokens inflate costs).

### 4. Hands-on Modeling
- Walk through `1-llms-vs-slms-model-selection-and-cost-math.ipynb` showing the cost calculator comparing Frontier, Flash, Reasoning, and Local SLM tiers.
