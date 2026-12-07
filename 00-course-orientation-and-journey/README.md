# 🚀 Module 00: AI-Core Course Orientation & Journey

> **Master Orientation Hub** for the AI-Core / Forward Deployed Engineer (FDE) Masterclass series.  
> This directory contains the official course presentation deck, teleprompter recording scripts (Hinglish dialogue and English production guide), and the macro pedagogical architecture.

---

## 📁 Orientation Assets

| Asset | Format | Purpose | File Link |
| :--- | :--- | :--- | :--- |
| **Official Orientation Deck** | `.pptx` (13 Slides) | The definitive presentation deck styled with the custom theme, illustrations, and speaker notes | [The-Forward-Deployed-Engineer-your-AI-Core-journey.pptx](file:///Users/adarshchaudhary/Desktop/learning/ai-core/00-course-orientation-and-journey/slides/The-Forward-Deployed-Engineer-your-AI-Core-journey.pptx) |
| **Hinglish Teleprompter Script** | Markdown | Pure conversational dialogue for recording with exact visual and slide change cues | [course_intro_hinglish_teleprompter_script.md](file:///Users/adarshchaudhary/Desktop/learning/ai-core/00-course-orientation-and-journey/scripts/course_intro_hinglish_teleprompter_script.md) |
| **English Recording Script** | Markdown | Comprehensive instructor reference with YouTube packaging, chapters, and slide breakdown | [course_intro_youtube_script.md](file:///Users/adarshchaudhary/Desktop/learning/ai-core/00-course-orientation-and-journey/scripts/course_intro_youtube_script.md) |
| **YouTube Thumbnail Suite** | `.pptx` + `.html` + `.png` | Reusable 16:9 thumbnail templates, interactive web studio & CLI generator for all modules | [thumbnails/](file:///Users/adarshchaudhary/Desktop/learning/ai-core/00-course-orientation-and-journey/thumbnails/) |

---

## 🗺️ Slide Deck Overview (13 Slides)

```mermaid
flowchart TD
    S1["Slide 01: AI-Core Title<br/><i>Turn capability into systems</i>"] --> S2["Slide 02: The Route Ahead<br/><i>Role, Gap & 6 Modules</i>"]
    S2 --> S3["Slide 03: The Role<br/><i>Build + Architect | Own Outcome</i>"]
    S3 --> S4["Slide 04: The Deployment Gap<br/><i>Prototype to Production</i>"]
    S4 --> S5["Slide 05: The Curriculum<br/><i>Build capability, then system</i>"]
    S5 --> S6["Slide 06: One Progressive Path<br/><i>Macro Overview</i>"]
    S6 --> S7["Slide 07: Mod 01 — The Brain<br/><i>Foundations & Schemas</i>"]
    S7 --> S8["Slide 08: Mod 02 — Knowledge<br/><i>Retrieve, Rerank, Generate</i>"]
    S8 --> S9["Slide 09: Mod 03 — Autonomy<br/><i>Reason, Act, Observe (5 Frameworks)</i>"]
    S9 --> S10["Slide 10: Mod 04 — The Protocol<br/><i>Model Context Protocol (MCP)</i>"]
    S10 --> S11["Slide 11: Mod 05 — The Glue<br/><i>Systems, Workflows (n8n), Trust</i>"]
    S11 --> S12["Slide 12: Mod 06 — The Standard<br/><i>Golden Sets, Judging, CI/CD Gates</i>"]
    S12 --> S13["Slide 13: Your AI-Core Journey<br/><i>Launch Module 01</i>"]

    style S1 fill:#1E293B,stroke:#38BDF8,stroke-width:2px,color:#F8FAFC
    style S6 fill:#1E293B,stroke:#38BDF8,stroke-width:2px,color:#F8FAFC
    style S13 fill:#1E293B,stroke:#38BDF8,stroke-width:2px,color:#F8FAFC
```

---

## 🗺️ The 6-Module Curriculum Journey

1. [**Module 01: LLM Foundations and Prompting**](file:///Users/adarshchaudhary/Desktop/learning/ai-core/module-01-llm-foundations-and-prompting/) *(FDE Module 07)*
   - Tokenization math, BPE, probabilities, temperature, top-p/top-k.
   - Few-shot prompting, Chain-of-Thought (CoT), ReAct pattern.
   - Guaranteed deterministic structured outputs with Pydantic and Gemini response schemas.

2. [**Module 02: RAG Deep Dive**](file:///Users/adarshchaudhary/Desktop/learning/ai-core/module-02-rag-deep-dive/) *(FDE Module 08)*
   - Semantic chunking, vector embeddings, dense vs sparse retrieval.
   - Hybrid Search with Reciprocal Rank Fusion (RRF) combining BM25 and vector search.
   - Cross-encoder rerankers, HyDE, Multi-Query generation, and Agentic Self-RAG.

3. [**Module 03: AI Agents and Workflows**](file:///Users/adarshchaudhary/Desktop/learning/ai-core/module-03-ai-agents-and-workflows/) *(FDE Module 09)*
   - Agent anatomy: reasoning loops, tool calling, memory, and shared state.
   - The 5 Frameworks in sequence:
     1. OpenAI Agents SDK / Swarm
     2. LangChain & LangGraph Core
     3. CrewAI (collaborative multi-agent crews)
     4. LangGraph Advanced (stateful cyclical graphs, checkpointers, human approval gates)
     5. Microsoft AutoGen (conversable group chats)

4. [**Module 04: MCP and Tool Integration**](file:///Users/adarshchaudhary/Desktop/learning/ai-core/module-04-mcp-and-tool-integration/) *(FDE Module 10)*
   - Anthropic's Model Context Protocol (MCP) universal standard.
   - Custom MCP server development using FastMCP and the Python SDK.
   - Stdio and SSE/HTTP network transports, tool/prompt/resource discovery.
   - Enterprise security, sandboxing, and audit logs.

5. [**Module 05: Enterprise Integration Glue**](file:///Users/adarshchaudhary/Desktop/learning/ai-core/module-05-enterprise-integration-glue/) *(FDE Module 11)*
   - Low-code orchestration with self-hosted n8n workflows.
   - Event-driven pipelines, webhooks, message queues, and Dead Letter Queues (DLQ).
   - OAuth 2.0 token refreshes, Role-Based Access Control (RBAC), and secret management.
   - Circuit breakers, rate-limiting handlers, and multi-model fallbacks.

6. [**Module 06: Evaluation and Testing**](file:///Users/adarshchaudhary/Desktop/learning/ai-core/module-06-evaluation-and-testing/) *(FDE Module 12)*
   - The RAG Triad: Faithfulness, Answer Relevance, Context Precision using Ragas & TruLens.
   - LLM-as-a-Judge automated grading and synthetic test set generation.
   - Adversarial red-teaming: Prompt injection, jailbreak defense, PII masking.
   - Full-stack tracing and observability with OpenTelemetry and Langfuse.

---

## 🛠️ Zero-Cost Developer Setup

Every notebook in this curriculum is designed to run with **zero upfront cost**:

### 1. Google Colab + Google Gemini API (Recommended)
1. Open any notebook in [Google Colab](https://colab.research.google.com).
2. Get a free API key from [Google AI Studio](https://aistudio.google.com/).
3. In Colab, click the **Secrets** icon (🔑) on the left sidebar:
   - Add a secret named `GEMINI_API_KEY` and paste your key.
   - Enable notebook access.
4. Run the notebook! The cells automatically pull the key without exposing credentials in code.

### 2. Local Setup (Ollama / Python venv)
```bash
# Clone and enter the repository
cd ai-core

# Create a virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install required packages
pip install google-genai pydantic python-dotenv

# For local offline models:
# Install Ollama from https://ollama.com
ollama run llama3.2
```
