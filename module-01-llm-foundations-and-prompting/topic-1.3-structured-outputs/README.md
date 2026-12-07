# Topic 1.3 (FDE 7.3) — Structured Outputs & Constrained Decoding

> **Module**: Module 01 — LLM Foundations & Production Prompting (FDE Module 07)  
> **Topic**: 1.3 — Structured Outputs, Pydantic & Constrained Decoding

---

## 🎯 Curriculum Concepts Covered

- [x] **Native JSON Mode**: `response_format={"type": "json_object"}` in Gemini and OpenAI APIs; syntax vs schema guarantees.
- [x] **Pydantic Type Safety**: Schema enforcement with `BaseModel`, `Field`, custom validators, and type coercion.
- [x] **Function & Tool Calling for Extraction**: Binding schema parameters to external tool contracts.
- [x] **Logits-Level Constrained Decoding**: Finite State Machine (FSM) token masking (Outlines / vLLM / Guidance) for 100% syntactically valid JSON.
- [x] **Streaming Structured Outputs**: Partial JSON parsing (`jiter` / stream buffering) for real-time frontend table hydration.
- [x] **Auto-Repair Pattern**: Multi-turn self-healing reflection capturing Pydantic `ValidationError` traces.
- [x] **Production Project**: End-to-end Invoice & Receipt Data Extractor pipeline.

---

## 📁 Topic 1.3 Assets

| Asset | Type | Description | Link |
| :--- | :--- | :--- | :--- |
| **Structured Outputs Deck** | `.pptx` (5 Slides) | Presentation covering JSON mode, Pydantic, logits-level constrained decoding, streaming JSON, and auto-repair | [Day5_Structured_Outputs.pptx](file:///Users/adarshchaudhary/Desktop/learning/ai-core/module-01-llm-foundations-and-prompting/topic-1.3-structured-outputs/slides/Day5_Structured_Outputs.pptx) |
| **Structured Outputs Lab** | `.ipynb` (20 Cells) | Colab notebook with Pydantic schemas, function calling, logits masking simulation, partial streaming parser, and invoice extractor | [1-structured-outputs-pydantic-and-json-schemas.ipynb](file:///Users/adarshchaudhary/Desktop/learning/ai-core/module-01-llm-foundations-and-prompting/topic-1.3-structured-outputs/notebooks/1-structured-outputs-pydantic-and-json-schemas.ipynb) |
| **Hinglish Teleprompter Script** | Markdown | Teleprompter recording script covering Pydantic, constrained decoding, streaming JSON, and self-healing | [hinglish_teleprompter_script_structured_outputs.md](file:///Users/adarshchaudhary/Desktop/learning/ai-core/module-01-llm-foundations-and-prompting/topic-1.3-structured-outputs/scripts/hinglish_teleprompter_script_structured_outputs.md) |
| **English Production Script** | Markdown | Instructor reference with timestamps, OBS scenes, and whiteboard architecture guide | [youtube_script_structured_outputs.md](file:///Users/adarshchaudhary/Desktop/learning/ai-core/module-01-llm-foundations-and-prompting/topic-1.3-structured-outputs/scripts/youtube_script_structured_outputs.md) |
