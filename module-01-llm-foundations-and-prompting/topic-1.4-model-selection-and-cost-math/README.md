# Topic 1.4 (FDE 7.4) — Model Selection, SLMs vs. LLMs & Cost Math

> **Module**: Module 01 — LLM Foundations & Production Prompting (FDE Module 07)  
> **Topic**: 1.4 — Model Selection, Reasoning Models (DeepSeek R1), SLMs & Production Cost Math

---

## 🎯 Curriculum Concepts Covered

- [x] **LLMs vs. SLMs**: Parameter scale, hardware footprints, compute constraints, and privacy trade-offs.
- [x] **Small Language Models (SLMs)**: Microsoft Phi-4 (14B), Llama 3.2 (1B/3B), and Mistral NeMo.
- [x] **The Reasoning Frontier**: DeepSeek R1 and OpenAI o1/o3; understanding **Test-Time Compute** and internal thinking traces (`<think> ... </think>`).
- [x] **Thinking Token Economics**: Financial modeling of test-time compute vs. fast Flash models.
- [x] **The 3D Selection Matrix**: Balancing Latency (TTFT), Quality (Benchmarks), and Cost ($/1M tokens).
- [x] **Token Cost Math at Scale**: Estimating monthly enterprise bills across 10k, 100k, and 1M daily query tiers.
- [x] **Local Inference with Ollama**: Zero marginal cost, air-gapped deployment, and sub-50ms latency.
- [x] **Know vs. Behave**: Determining when retrieval (RAG) beats fine-tuning, and when few-shot prompt schemas suffice.
- [x] **Interactive Production Deployment**: Gradio Model Deployment UI & Product Review Intelligence App.

---

## 📁 Topic 1.4 Assets

| Asset | Type | Description | Link |
| :--- | :--- | :--- | :--- |
| **Model Selection Deck** | `.pptx` (14 Slides) | Presentation covering LLMs vs SLMs, Phi-4, Ollama, DeepSeek R1 reasoning models, and 3D cost math | [Day6_LLMs_vs_SLMs.pptx](file:///Users/adarshchaudhary/Desktop/learning/ai-core/module-01-llm-foundations-and-prompting/topic-1.4-model-selection-and-cost-math/slides/Day6_LLMs_vs_SLMs.pptx) |
| **Model Selection Lab** | `.ipynb` (13 Cells) | Colab notebook with Ollama connection, model pricing table, reasoning model simulation, and recommendation engine | [1-llms-vs-slms-model-selection-and-cost-math.ipynb](file:///Users/adarshchaudhary/Desktop/learning/ai-core/module-01-llm-foundations-and-prompting/topic-1.4-model-selection-and-cost-math/notebooks/1-llms-vs-slms-model-selection-and-cost-math.ipynb) |
| **Gradio Deployment Lab** | `.ipynb` | Hands-on notebook deploying model test harnesses with Gradio Interfaces and Blocks | [2-gradio-model-deployment-ui.ipynb](file:///Users/adarshchaudhary/Desktop/learning/ai-core/module-01-llm-foundations-and-prompting/topic-1.4-model-selection-and-cost-math/notebooks/2-gradio-model-deployment-ui.ipynb) |
| **Hinglish Teleprompter Script** | Markdown | Teleprompter recording dialogue covering 3D matrix, SLMs, DeepSeek R1 reasoning models, and cost math | [hinglish_teleprompter_script_model_selection_and_cost.md](file:///Users/adarshchaudhary/Desktop/learning/ai-core/module-01-llm-foundations-and-prompting/topic-1.4-model-selection-and-cost-math/scripts/hinglish_teleprompter_script_model_selection_and_cost.md) |
| **English Production Script** | Markdown | Comprehensive instructor recording guide with timestamps, OBS scenes, and whiteboard diagrams | [youtube_script_model_selection_and_cost.md](file:///Users/adarshchaudhary/Desktop/learning/ai-core/module-01-llm-foundations-and-prompting/topic-1.4-model-selection-and-cost-math/scripts/youtube_script_model_selection_and_cost.md) |
| **Production App Code** | Python / Gradio | Full standalone web application for Product Review Intelligence | [product_review_intelligence](file:///Users/adarshchaudhary/Desktop/learning/ai-core/module-01-llm-foundations-and-prompting/topic-1.4-model-selection-and-cost-math/code/product_review_intelligence/) |
