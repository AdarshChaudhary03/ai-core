import json, os

def make_nb(cells):
    return {
        "cells": cells,
        "metadata": {
            "language_info": {"name": "python"},
            "orig_nbformat": 4
        },
        "nbformat": 4,
        "nbformat_minor": 2
    }

def md(source):
    return {"cell_type": "markdown", "metadata": {}, "source": [line + "\n" for line in source.split("\n")]}

def code(source):
    return {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [line + "\n" for line in source.split("\n")]}

out_dir = "/Users/adarshchaudhary/Desktop/learning/rag_notebooks/self_rag"

# ==============================================================================
# NOTEBOOK 01: Adaptive Retrieval & Relevance Filtering
# ==============================================================================
nb1_cells = [
    md("""# 🎯 Self-RAG Stage 1: Adaptive Retrieval & Relevance Filtering (`[Retrieve]` & `[IsREL]`)
### *Self-Reflective RAG Curriculum — Stage 1: Routing Decisions & Relevance Evaluation*

> **Paper Reference**: *Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection (Asai et al., 2023)*

---

### 🗺️ System Architecture Reference
In traditional RAG systems, every single question blindly triggers document retrieval. This creates severe performance bottlenecks:
1. **Unnecessary Latency**: Simple queries (e.g., *"What is 2+2?"* or general greetings) waste compute searching vector stores.
2. **Context Poisoning**: Retrieving irrelevant documents for general queries introduces noise into the prompt.

**Self-RAG Stage 1** solves this by introducing two key reflection steps:
1. **Adaptive Retrieval (`[Retrieve]`)**: An LLM router evaluates if the query requires external document retrieval (`should_retrieve=True`) or can be answered directly using parametric memory.
2. **Document Relevance Filtering (`[IsREL]`)**: Every retrieved document chunk is individually evaluated for contextual relevance, discarding irrelevant noise before generation.

```
                    ┌─────────────────────────┐
                    │      User Question      │
                    └────────────┬────────────┘
                                 │
                    ┌────────────▼────────────┐
                    │ Decide Retrieval        │
                    │      [Retrieve]         │
                    └──────┬───────────┬──────┘
                           │           │
                     [True]│           │[False]
                           ▼           ▼
                   ┌──────────┐     ┌────────────────────┐
                   │ Retrieve │     │ Direct Generation  │
                   └────┬─────┘     └────────────────────┘
                        │
                   ┌────▼─────────────────────┐
                   │ Relevance Filter [IsREL] │
                   └──────────────────────────┘
```
"""),
    code("""# ----------------------------------------------------------------------
# 📦 Step 0: Install Dependencies & Setup Setup Environment
# ----------------------------------------------------------------------
%pip install -q langchain langchain-community langchain-google-genai faiss-cpu pydantic python-dotenv

import os
from dotenv import load_dotenv

load_dotenv()

# Set your API Key
if not os.environ.get("GOOGLE_API_KEY"):
    os.environ["GOOGLE_API_KEY"] = "YOUR_GEMINI_API_KEY"
"""),
    code("""# ----------------------------------------------------------------------
# 📚 Step 1: Ingest Documents & Build FAISS Vector Store
# ----------------------------------------------------------------------
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_google_genai import GoogleGenerativeAIEmbeddings

# Load sample domain documents
docs = (
    PyPDFLoader("./documents/Company_Policies.pdf").load()
    + PyPDFLoader("./documents/Company_Profile.pdf").load()
    + PyPDFLoader("./documents/Product_and_Pricing.pdf").load()
)

# Chunk text into manageable segments
text_splitter = RecursiveCharacterTextSplitter(chunk_size=600, chunk_overlap=150)
chunks = text_splitter.split_documents(docs)

# Build FAISS vector store index
embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
vectorstore = FAISS.from_documents(chunks, embeddings)
retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

print(f"✅ Ingested {len(docs)} documents into {len(chunks)} chunks.")
"""),
    md("""---
## 🎯 Step 2: Define State Schema & Pydantic Structured Schemas

We define the `GraphState` TypedDict and Pydantic models for structured routing and document relevance evaluation.
"""),
    code("""from typing import List, TypedDict
from pydantic import BaseModel, Field
from langchain_core.documents import Document

# 1. State Definition
class GraphState(TypedDict):
    question: str
    retrieval_query: str
    should_retrieve: bool
    docs: List[Document]
    relevant_docs: List[Document]
    context: str
    generation: str

# 2. Schema for Adaptive Retrieval [Retrieve]
class ShouldRetrieveSchema(BaseModel):
    should_retrieve: bool = Field(
        description="True if external domain-specific company documents/policies are needed to answer. False if general knowledge or greeting."
    )

# 3. Schema for Document Relevance [IsREL]
class IsRelevantSchema(BaseModel):
    is_relevant: bool = Field(
        description="True if the document chunk contains factual details directly helpful for answering the question."
    )
"""),
    md("""---
## 🧠 Step 3: Implement Stage 1 Nodes (`decide_retrieval` & `filter_relevance`)
"""),
    code("""from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)

# Node 1: Decide Retrieval [Retrieve]
def decide_retrieval(state: GraphState) -> dict:
    question = state["question"]
    system_prompt = (
        "You are an intelligent query router.\n"
        "Decide if the query requires company-specific documents, policies, or pricing facts (True),\n"
        "or if it is a general question/greeting that can be answered directly (False)."
    )
    structured_llm = llm.with_structured_output(ShouldRetrieveSchema)
    res = structured_llm.invoke([
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": f"Query: {question}"}
    ])
    return {
        "should_retrieve": res.should_retrieve,
        "retrieval_query": question
    }

# Node 2: Document Relevance Filter [IsREL]
def filter_relevance(state: GraphState) -> dict:
    question = state["question"]
    docs = state.get("docs", [])
    system_prompt = (
        "You are a strict document relevance grader.\n"
        "Evaluate if the document chunk has contextual signal to help answer the question."
    )
    structured_llm = llm.with_structured_output(IsRelevantSchema)
    relevant_docs = []
    
    for doc in docs:
        res = structured_llm.invoke([
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"Question: {question}\nDocument:\n{doc.page_content}"}
        ])
        if res.is_relevant:
            relevant_docs.append(doc)
            
    context_str = "\\n\\n".join([d.page_content for d in relevant_docs])
    return {
        "relevant_docs": relevant_docs,
        "context": context_str
    }
"""),
    md("""---
## 🧪 Step 4: Test Stage 1 Nodes on Real Queries
"""),
    code("""# Test Case 1: General Query (No Retrieval Needed)
q1 = "What is the capital of France?"
res1 = decide_retrieval({"question": q1})
print(f"❓ Query: '{q1}' -> Should Retrieve? {res1['should_retrieve']}")

# Test Case 2: Domain Policy Query (Retrieval Required)
q2 = "What is the refund policy for canceled software subscriptions?"
res2 = decide_retrieval({"question": q2})
print(f"❓ Query: '{q2}' -> Should Retrieve? {res2['should_retrieve']}")

if res2["should_retrieve"]:
    retrieved = retriever.invoke(q2)
    rel_res = filter_relevance({"question": q2, "docs": retrieved})
    print(f"🔍 Retrieved {len(retrieved)} docs -> Retained {len(rel_res['relevant_docs'])} relevant docs.")
"""),
    md("""---
## 💡 Summary & What's Next

### Key Takeaways:
1. **Adaptive Retrieval (`[Retrieve]`)** prevents wasting vector database queries on general questions.
2. **Relevance Filtering (`[IsREL]`)** strips out noise from retrieved context before sending it to the generator.

### ⏭️ In Notebook 02:
We will learn **Factuality Check (`[IsSUP]`)** and **Self-Correction Revision** to catch and fix hallucinations automatically!
""")
]

with open(f"{out_dir}/01_adaptive_retrieval_and_relevance.ipynb", "w") as f:
    json.dump(make_nb(nb1_cells), f, indent=2)


# ==============================================================================
# NOTEBOOK 02: Grounding & Factuality Check
# ==============================================================================
nb2_cells = [
    md("""# ⚖️ Self-RAG Stage 2: Grounding Evaluation & Self-Correction (`[IsSUP]` & Revision)
### *Self-Reflective RAG Curriculum — Stage 2: Hallucination Detection & Answer Revision*

---

### 🗺️ System Architecture Reference
Even when relevant documents are retrieved, LLMs can introduce **hallucinations** — fabricating claims not present in the source text.

**Self-RAG Stage 2** introduces:
1. **Grounding Evaluation (`[IsSUP]`)**: An uncompromising auditor node checks if every statement in the draft response is strictly supported by the context (`fully_supported`, `partially_supported`, `not_supported`).
2. **Self-Correction Revision Node (`revise_answer`)**: If a draft contains hallucinations (`partially_supported` or `not_supported`), it enters an automatic revision loop to strip ungrounded claims.

```
                    ┌─────────────────────────┐
                    │   Generate from Context │
                    └────────────┬────────────┘
                                 │
                    ┌────────────▼────────────┐
                    │  Factuality Check       │
                    │        [IsSUP]          │
                    └────────────┬────────────┘
                                 │
                         (Grounding State)
                         /       │       \
            [Fully Supported]    │      [Not Supported / Partial]
                  /              │              \
                 ▼               │               ▼
           (Next Stage)          │       ┌────────────────┐
                                 └───────┤ Revise Answer  ├───────┐
                                         └────────────────┘       │
                                                 ▲                │
                                                 └────────────────┘ (Retry Loop)
```
"""),
    code("""# ----------------------------------------------------------------------
# 📦 Step 0: Environment & Dependencies
# ----------------------------------------------------------------------
%pip install -q langchain langchain-google-genai pydantic python-dotenv

import os
from dotenv import load_dotenv
from typing import List, TypedDict, Literal
from pydantic import BaseModel, Field

load_dotenv()
if not os.environ.get("GOOGLE_API_KEY"):
    os.environ["GOOGLE_API_KEY"] = "YOUR_GEMINI_API_KEY"
"""),
    md("""---
## 🎯 Step 1: Define Grounding Schema (`IsSupportedSchema`)
"""),
    code("""class IsSupportedSchema(BaseModel):
    grounding_status: Literal["fully_supported", "partially_supported", "not_supported"] = Field(
        description=(
            "fully_supported: All statements are directly traceable to context.\\n"
            "partially_supported: Contains correct facts, but also includes ungrounded statements/hallucinations.\\n"
            "not_supported: Completely fabricated answer with zero context support."
        )
    )
    extracted_evidence: List[str] = Field(
        description="List of specific sentences from context that justify the grounding decision."
    )

class GraphState(TypedDict):
    question: str
    context: str
    generation: str
    is_supported: str
    retries: int
"""),
    md("""---
## 🧠 Step 2: Implement Grounding Check & Answer Revision Nodes
"""),
    code("""from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)

# Node 1: Factuality Check [IsSUP]
def check_grounding(state: GraphState) -> dict:
    question = state["question"]
    generation = state["generation"]
    context = state["context"]
    
    system_prompt = (
        "You are an uncompromising fact-checking auditor.\\n"
        "Analyze the provided context and the generated answer.\\n"
        "Grade if the generated answer is fully_supported, partially_supported, or not_supported by context.\\n"
        "Any claim not directly stated in the context must classify the response as partially or not supported."
    )
    structured_llm = llm.with_structured_output(IsSupportedSchema)
    res = structured_llm.invoke([
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": f"Context:\\n{context}\\n\\nGenerated Answer:\\n{generation}\\n\\nQuestion: {question}"}
    ])
    return {"is_supported": res.grounding_status}

# Node 2: Self-Correction Revise Answer Node
def revise_answer(state: GraphState) -> dict:
    question = state["question"]
    generation = state["generation"]
    context = state["context"]
    retries = state.get("retries", 0)
    
    system_prompt = (
        "You are a strict, objective facts-only editor.\\n"
        "Revise the draft answer against the Context. Remove any facts, assumptions, or embellishments "
        "that are NOT 100% grounded in the text. Output ONLY the strictly grounded revision."
    )
    res = llm.invoke([
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": f"Context:\\n{context}\\n\\nDraft Answer:\\n{generation}\\n\\nQuestion: {question}"}
    ])
    return {
        "generation": res.content,
        "retries": retries + 1
    }
"""),
    md("""---
## 🧪 Step 3: Test Grounding Detection & Self-Correction Revision
"""),
    code("""context = "Company Tier-1 Support offers a 30-day money-back guarantee for all annual subscriptions."
question = "What is the refund policy?"

# Test 1: Fully Grounded Draft
draft_good = "Annual subscriptions come with a 30-day money-back guarantee."
eval_good = check_grounding({"question": question, "context": context, "generation": draft_good})
print(f"Draft 1: '{draft_good}'\\n-> Grounding Status: {eval_good['is_supported']}\\n")

# Test 2: Hallucinated Draft (Contains fabricated 24/7 phone claim)
draft_bad = "Annual subscriptions have a 30-day money-back guarantee and include free 24/7 phone support."
eval_bad = check_grounding({"question": question, "context": context, "generation": draft_bad})
print(f"Draft 2: '{draft_bad}'\\n-> Grounding Status: {eval_bad['is_supported']}")

if eval_bad["is_supported"] != "fully_supported":
    revised = revise_answer({"question": question, "context": context, "generation": draft_bad, "retries": 0})
    eval_revised = check_grounding({"question": question, "context": context, "generation": revised["generation"]})
    print(f"\\n✨ Revised Answer: '{revised['generation']}'")
    print(f"-> Revised Grounding Status: {eval_revised['is_supported']}")
"""),
    md("""---
## 💡 Summary & What's Next

### Key Takeaways:
1. **Factuality Auditor (`[IsSUP]`)** reliably detects hallucinations before answers reach the user.
2. **Answer Revision (`revise_answer`)** strips ungrounded claims, ensuring strict compliance with knowledge sources.

### ⏭️ In Notebook 03:
We will explore **Usefulness Evaluation (`[IsUSE]`)** and **Query Rewriting**!
""")
]

with open(f"{out_dir}/02_grounding_factuality_check.ipynb", "w") as f:
    json.dump(make_nb(nb2_cells), f, indent=2)


# ==============================================================================
# NOTEBOOK 03: Usefulness & Query Rewriting
# ==============================================================================
nb3_cells = [
    md("""# 🔄 Self-RAG Stage 3: Semantic Alignment & Query Optimization (`[IsUSE]` & Query Rewriting)
### *Self-Reflective RAG Curriculum — Stage 3: Usefulness Evaluation & Vector Query Optimization*

---

### 🗺️ System Architecture Reference
Factuality alone does not guarantee a good user experience. An answer can be 100% factually grounded (e.g., *"I don't know"*) while being completely **useless** to the user.

**Self-RAG Stage 3** introduces:
1. **Usefulness Evaluation (`[IsUSE]`)**: Checks if the grounded answer directly and helpfully answers the query (`useful` vs. `not_useful`).
2. **Query Rewriter (`rewrite_query`)**: If an answer is not useful (e.g., initial retrieval failed to fetch relevant documents), the query is rewritten into an optimized semantic search query for re-retrieval.

```
                    ┌─────────────────────────┐
                    │    Grounded Answer      │
                    └────────────┬────────────┘
                                 │
                    ┌────────────▼────────────┐
                    │    Usefulness Check     │
                    │        [IsUSE]          │
                    └────────────┬────────────┘
                                 │
                         (Is Answer Useful?)
                         /               \
                    [Useful]         [Not Useful]
                       /                   \
                      ▼                     ▼
                ┌──────────┐      ┌──────────────────┐
                │  END     │      │  Rewrite Query   ├──────┐
                └──────────┘      └──────────────────┘      │
                                            ▲               │
                                            └───────────────┘ (Re-Retrieve)
```
"""),
    code("""# ----------------------------------------------------------------------
# 📦 Step 0: Environment & Dependencies
# ----------------------------------------------------------------------
%pip install -q langchain langchain-google-genai pydantic python-dotenv

import os
from dotenv import load_dotenv
from typing import TypedDict, Literal
from pydantic import BaseModel, Field

load_dotenv()
if not os.environ.get("GOOGLE_API_KEY"):
    os.environ["GOOGLE_API_KEY"] = "YOUR_GEMINI_API_KEY"
"""),
    md("""---
## 🎯 Step 1: Define Usefulness Schema (`IsUsefulSchema`)
"""),
    code("""class IsUsefulSchema(BaseModel):
    usefulness_status: Literal["useful", "not_useful"] = Field(
        description="useful if the generated response directly answers the user query. not_useful if it deflects or states no information found."
    )
    usefulness_reason: str = Field(
        description="Concise logical explanation of usefulness decision."
    )

class GraphState(TypedDict):
    question: str
    retrieval_query: str
    generation: str
    is_useful: str
    reason: str
    rewrite_tries: int
"""),
    md("""---
## 🧠 Step 2: Implement Usefulness & Query Rewriter Nodes
"""),
    code("""from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)

# Node 1: Usefulness Evaluation [IsUSE]
def check_usefulness(state: GraphState) -> dict:
    question = state["question"]
    generation = state["generation"]
    
    system_prompt = (
        "You are an alignment evaluator assessing semantic satisfaction.\\n"
        "Check if the generated response directly and helpfully answers the user's specific question.\\n"
        "If it avoids answering or tells the user 'No information found', classify it as not_useful."
    )
    structured_llm = llm.with_structured_output(IsUsefulSchema)
    res = structured_llm.invoke([
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": f"Question: {question}\\n\\nGenerated Response:\\n{generation}"}
    ])
    return {
        "is_useful": res.usefulness_status,
        "reason": res.usefulness_reason
    }

# Node 2: Query Rewriter Node
def rewrite_query(state: GraphState) -> dict:
    question = state["question"]
    current_query = state.get("retrieval_query", question)
    rewrite_tries = state.get("rewrite_tries", 0)
    
    system_prompt = (
        "You are an expert query optimizer for vector search engines.\\n"
        "Rewrite the failed query to enhance match rate over corporate PDF embeddings.\\n"
        "Focus on core entities and keywords. Avoid conversational filler."
    )
    res = llm.invoke([
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": f"Original Question: {question}\\nPrevious Query: {current_query}"}
    ])
    return {
        "retrieval_query": res.content,
        "rewrite_tries": rewrite_tries + 1
    }
"""),
    md("""---
## 🧪 Step 3: Test Usefulness & Query Rewriting
"""),
    code("""question = "How do I upgrade my enterprise tier account limits?"

# Test 1: Deflective / Non-useful response
gen_useless = "I'm sorry, I could not find information regarding upgrading account limits in the database."
eval_useless = check_usefulness({"question": question, "generation": gen_useless})
print(f"Response 1: '{gen_useless}'")
print(f"-> Usefulness Status: {eval_useless['is_useful']} ({eval_useless['reason']})\\n")

if eval_useless["is_useful"] == "not_useful":
    rewritten = rewrite_query({"question": question, "retrieval_query": question, "rewrite_tries": 0})
    print(f"🔄 Original Query: '{question}'")
    print(f"✨ Rewritten Search Query: '{rewritten['retrieval_query']}'")
"""),
    md("""---
## 💡 Summary & What's Next

### Key Takeaways:
1. **Usefulness Evaluation (`[IsUSE]`)** ensures the final answer provides genuine utility to the user.
2. **Query Rewriting (`rewrite_query`)** dynamically reformulates search queries when initial vector retrieval fails.

### ⏭️ In Notebook 04:
We will assemble the complete **End-to-End Self-RAG LangGraph State Machine**!
""")
]

with open(f"{out_dir}/03_usefulness_and_query_rewriting.ipynb", "w") as f:
    json.dump(make_nb(nb3_cells), f, indent=2)


# ==============================================================================
# NOTEBOOK 04: Complete Self-RAG System
# ==============================================================================
nb4_cells = [
    md("""# 🏆 Self-RAG Grand Finale: The Complete End-to-End Self-Reflective RAG System
### *Self-Reflective RAG Curriculum — Stage 4: Production-Ready Master LangGraph Pipeline*

---

### 🗺️ System Architecture Reference
This master notebook combines all reflection components into a production-grade **LangGraph State Machine**:

```
                       [User Question]
                              │
                    ┌─────────▼─────────┐
                    │  Decide Retrieval │
                    └─────────┬─────────┘
                              │
                    (Is Retrieval Needed?)
                     /                 \
                 [No]                   [Yes]
                   /                     \
        ┌─────────▼──────────┐     ┌──────▼──────┐
        │ Direct Generation  │     │   Retrieve  │
        └─────────┬──────────┘     └──────┬──────┘
                  │                       │
                  │              ┌────────▼────────┐
                  │              │ Relevance Filter│◄────────────────────────┐
                  │              └────────┬────────┘                         │
                  │                       │                                  │
                  │              (Any Relevant Docs?)                        │
                  │               /                \                         │
                  │            [No]                [Yes]                     │
                  │             /                    \                       │
                  │    ┌───────▼───────┐     ┌───────▼───────┐               │
                  │    │  No Relevant  │     │ Generate from │               │
                  │    │  Docs Node    │     │    Context    │               │
                  │    └───────┬───────┘     └───────┬───────┘               │
                  │            │                     │                       │
                  │            │             ┌───────▼───────┐               │
                  │            │             │  Is Supported │◄────────┐     │
                  │            │             │ (Factuality)  │         │     │
                  │            │             └───────┬───────┘         │     │
                  │            │                     │                 │     │
                  │            │             (Grounding State)         │     │
                  │            │             /       │        \        │     │
                  │            │      [Full]     [Partial]     [None]  │     │
                  │            │       /             │            \    │     │
                  │            │      │       ┌──────▼────────┐   ┌────┴──┐  │
                  │            │      │       │ Revise Answer │   │Max    │  │
                  │            │      │       └──────┬────────┘   │Retries│  │
                  │            │      │              │            │Hit?   │  │
                  │            │      │              └────────────┼───┬───┘  │
                  │            │      │                           │   │[Yes] │
                  │            │      │                          [No] │      │
                  │            │      │                               │      │
                  │            │      └──────────────┬────────────────┼──────┼─┐
                  │            │                     │                │      │ │
                  │            │             ┌───────▼───────┐        │      │ │
                  │            │             │    Is Useful  │        │      │ │
                  │            │             │ (Satisfaction)│        │      │ │
                  │            │             └───────┬───────┘        │      │ │
                  │            │                     │                │      │ │
                  │            │              (Is Useful?)            │      │ │
                  │            │              /         \             │      │ │
                  │            │          [Yes]         [No]          │      │ │
                  │            │           /               \          │      │ │
                  │            │          │         ┌───────▼───────┐ │      │ │
                  │            │          │         │ Rewrite Query │ │      │ │
                  │            │          │         └───────┬───────┘ │      │ │
                  │            │          │                 │         │      │ │
                  │            │          │         (Max Rewrite    │ │      │ │
                  │            │          │          Tries Hit?)    │ │      │ │
                  │            │          │          /         \    │ │      │ │
                  │            │          │       [No]         [Yes]│ │      │ │
                  │            │          │       /               \ │ │      │ │
                  │            │          │      └─────────────────┼┼─┼──────┼─┘
                  │            │          │                        ││ │      │
                  │            │          │                        └┼─┼──────┘
                  │            │          │                         │ │
                  │            └──────────┼───────────┐             │ │
                  │                       │           │             │ │
                  ▼                       ▼           ▼             ▼ ▼
               [ END ] ◄───────────────[ END ] ◄───[ END ] ◄─────[ END ]
            (General Ans)          (Final Ans)  (No Ans Found)  (Fallback)
```
"""),
    code("""# ----------------------------------------------------------------------
# 📦 Step 0: Imports & Multi-Provider Initialization
# ----------------------------------------------------------------------
%pip install -q langchain langchain-community langchain-google-genai langgraph faiss-cpu pydantic python-dotenv

import os
from dotenv import load_dotenv
from typing import List, TypedDict, Literal
from pydantic import BaseModel, Field

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_core.documents import Document

load_dotenv()
if not os.environ.get("GOOGLE_API_KEY"):
    os.environ["GOOGLE_API_KEY"] = "YOUR_GEMINI_API_KEY"

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)
"""),
    code("""# ----------------------------------------------------------------------
# 📚 Step 1: Ingest Documents & Build Vector Store
# ----------------------------------------------------------------------
docs = (
    PyPDFLoader("./documents/Company_Policies.pdf").load()
    + PyPDFLoader("./documents/Company_Profile.pdf").load()
    + PyPDFLoader("./documents/Product_and_Pricing.pdf").load()
)

text_splitter = RecursiveCharacterTextSplitter(chunk_size=600, chunk_overlap=150)
chunks = text_splitter.split_documents(docs)

embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
vectorstore = FAISS.from_documents(chunks, embeddings)
retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

print(f"✅ Vector store ready with {len(chunks)} chunks.")
"""),
    code("""# ----------------------------------------------------------------------
# 🎯 Step 2: Unified State Definition & Pydantic Schemas
# ----------------------------------------------------------------------
class GraphState(TypedDict):
    question: str
    retrieval_query: str
    should_retrieve: bool
    docs: List[Document]
    relevant_docs: List[Document]
    context: str
    generation: str
    is_supported: str
    is_useful: str
    reason: str
    retries: int
    rewrite_tries: int

class ShouldRetrieveSchema(BaseModel):
    should_retrieve: bool = Field(description="True if external company documents are needed.")

class IsRelevantSchema(BaseModel):
    is_relevant: bool = Field(description="True if document chunk is contextually relevant.")

class IsSupportedSchema(BaseModel):
    grounding_status: Literal["fully_supported", "partially_supported", "not_supported"] = Field(
        description="fully_supported, partially_supported, or not_supported by context."
    )

class IsUsefulSchema(BaseModel):
    usefulness_status: Literal["useful", "not_useful"] = Field(description="useful or not_useful.")
    usefulness_reason: str = Field(description="Reason for usefulness verdict.")
"""),
    code("""# ----------------------------------------------------------------------
# 🧠 Step 3: All Core Self-RAG Node Implementations
# ----------------------------------------------------------------------
def decide_retrieval(state: GraphState) -> dict:
    question = state["question"]
    system_prompt = "Decide if query requires company documents (True) or general knowledge (False)."
    res = llm.with_structured_output(ShouldRetrieveSchema).invoke([
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": f"Query: {question}"}
    ])
    return {"should_retrieve": res.should_retrieve, "retrieval_query": question}

def retrieve(state: GraphState) -> dict:
    query = state["retrieval_query"]
    return {"docs": retriever.invoke(query)}

def direct_generation(state: GraphState) -> dict:
    question = state["question"]
    res = llm.invoke([
        {"role": "system", "content": "Answer using general knowledge."},
        {"role": "user", "content": f"Question: {question}"}
    ])
    return {"generation": res.content}

def filter_relevance(state: GraphState) -> dict:
    question = state["question"]
    docs = state.get("docs", [])
    structured_llm = llm.with_structured_output(IsRelevantSchema)
    relevant_docs = []
    
    for doc in docs:
        res = structured_llm.invoke([
            {"role": "system", "content": "Grade document relevance to question."},
            {"role": "user", "content": f"Question: {question}\\nDoc: {doc.page_content}"}
        ])
        if res.is_relevant:
            relevant_docs.append(doc)
            
    context_str = "\\n\\n".join([d.page_content for d in relevant_docs])
    return {"relevant_docs": relevant_docs, "context": context_str}

def generate_from_context(state: GraphState) -> dict:
    question = state["question"]
    context = state["context"]
    res = llm.invoke([
        {"role": "system", "content": "Synthesize answer using ONLY context facts."},
        {"role": "user", "content": f"Context:\\n{context}\\n\\nQuestion: {question}"}
    ])
    return {"generation": res.content}

def no_relevant_docs(state: GraphState) -> dict:
    return {"generation": "I'm sorry, I could not locate any relevant documents to answer your question."}

def check_grounding(state: GraphState) -> dict:
    question = state["question"]
    generation = state["generation"]
    context = state["context"]
    res = llm.with_structured_output(IsSupportedSchema).invoke([
        {"role": "system", "content": "Grade grounding: fully_supported, partially_supported, or not_supported."},
        {"role": "user", "content": f"Context:\\n{context}\\n\\nAnswer:\\n{generation}\\n\\nQuestion: {question}"}
    ])
    return {"is_supported": res.grounding_status}

def revise_answer(state: GraphState) -> dict:
    question = state["question"]
    generation = state["generation"]
    context = state["context"]
    retries = state.get("retries", 0)
    res = llm.invoke([
        {"role": "system", "content": "Revise draft answer. Remove facts NOT grounded in Context."},
        {"role": "user", "content": f"Context:\\n{context}\\n\\nDraft:\\n{generation}\\n\\nQuestion: {question}"}
    ])
    return {"generation": res.content, "retries": retries + 1}

def check_usefulness(state: GraphState) -> dict:
    question = state["question"]
    generation = state["generation"]
    res = llm.with_structured_output(IsUsefulSchema).invoke([
        {"role": "system", "content": "Grade if answer is useful or not_useful."},
        {"role": "user", "content": f"Question: {question}\\nAnswer: {generation}"}
    ])
    return {"is_useful": res.usefulness_status, "reason": res.usefulness_reason}

def rewrite_query(state: GraphState) -> dict:
    question = state["question"]
    current_query = state.get("retrieval_query", question)
    rewrite_tries = state.get("rewrite_tries", 0)
    res = llm.invoke([
        {"role": "system", "content": "Rewrite query for vector database retrieval."},
        {"role": "user", "content": f"Question: {question}\\nPrevious: {current_query}"}
    ])
    return {"retrieval_query": res.content, "rewrite_tries": rewrite_tries + 1}
"""),
    code("""# ----------------------------------------------------------------------
# 🕸️ Step 4: Assemble & Compile LangGraph State Machine
# ----------------------------------------------------------------------
from langgraph.graph import StateGraph, END

workflow = StateGraph(GraphState)

# Add Nodes
workflow.add_node("decide_retrieval", decide_retrieval)
workflow.add_node("retrieve", retrieve)
workflow.add_node("direct_generation", direct_generation)
workflow.add_node("filter_relevance", filter_relevance)
workflow.add_node("generate_from_context", generate_from_context)
workflow.add_node("no_relevant_docs", no_relevant_docs)
workflow.add_node("check_grounding", check_grounding)
workflow.add_node("revise_answer", revise_answer)
workflow.add_node("check_usefulness", check_usefulness)
workflow.add_node("rewrite_query", rewrite_query)

# Entry Point
workflow.set_entry_point("decide_retrieval")

# Conditional Edge 1: Decide Retrieval
workflow.add_conditional_edges(
    "decide_retrieval",
    lambda state: "retrieve" if state["should_retrieve"] else "direct_generation",
    {"retrieve": "retrieve", "direct_generation": "direct_generation"}
)

workflow.add_edge("direct_generation", END)
workflow.add_edge("retrieve", "filter_relevance")

# Conditional Edge 2: Relevance Filter
workflow.add_conditional_edges(
    "filter_relevance",
    lambda state: "generate_from_context" if len(state.get("relevant_docs", [])) > 0 else "no_relevant_docs",
    {"generate_from_context": "generate_from_context", "no_relevant_docs": "no_relevant_docs"}
)

workflow.add_edge("no_relevant_docs", END)
workflow.add_edge("generate_from_context", "check_grounding")

# Conditional Edge 3: Factuality Check
def route_after_grounding(state: GraphState) -> str:
    if state["is_supported"] == "fully_supported":
        return "check_usefulness"
    if state.get("retries", 0) < 3:
        return "revise_answer"
    return "check_usefulness"

workflow.add_conditional_edges(
    "check_grounding",
    route_after_grounding,
    {"check_usefulness": "check_usefulness", "revise_answer": "revise_answer"}
)

workflow.add_edge("revise_answer", "check_grounding")

# Conditional Edge 4: Usefulness Check
def route_after_usefulness(state: GraphState) -> str:
    if state["is_useful"] == "useful":
        return "finalize"
    if state.get("rewrite_tries", 0) < 2:
        return "rewrite_query"
    return "finalize"

workflow.add_conditional_edges(
    "check_usefulness",
    route_after_usefulness,
    {"finalize": END, "rewrite_query": "rewrite_query"}
)

workflow.add_edge("rewrite_query", "retrieve")

# Compile Application
app = workflow.compile()
print("✅ Self-RAG LangGraph State Machine compiled successfully!")
"""),
    code("""# ----------------------------------------------------------------------
# 🧪 Step 5: Test All Real-World Scenarios
# ----------------------------------------------------------------------
def test_self_rag(question: str, scenario_name: str):
    print("=" * 80)
    print(f"🎬 Scenario: {scenario_name}")
    print(f"❓ Query: '{question}'")
    print("=" * 80)
    
    initial_state = {
        "question": question,
        "retrieval_query": question,
        "should_retrieve": True,
        "docs": [],
        "relevant_docs": [],
        "context": "",
        "generation": "",
        "is_supported": "",
        "is_useful": "",
        "reason": "",
        "retries": 0,
        "rewrite_tries": 0
    }
    
    final_state = app.invoke(initial_state)
    print(f"\\n🤖 Final Answer:\\n{final_state['generation']}")
    print(f"📊 Metadata: Retries={final_state.get('retries', 0)}, Rewrite Tries={final_state.get('rewrite_tries', 0)}")
    print("=" * 80 + "\\n")

# Scenario 1: General Parametric Knowledge (No Retrieval)
test_self_rag("What is photosynthesis?", "General Knowledge Query")

# Scenario 2: In-Domain Fact Query (Direct Grounded Generation)
test_self_rag("What is the refund policy for software subscriptions?", "In-Domain Policy Query")
"""),
    md("""---
## 📊 Traditional RAG vs. Corrective RAG (CRAG) vs. Self-RAG

| Feature / Metric | Traditional RAG | Corrective RAG (CRAG) | Self-RAG (Self-Reflective) |
| :--- | :--- | :--- | :--- |
| **Retrieval Trigger** | Always (Blind retrieval) | Always (Blind retrieval) | **Adaptive (`[Retrieve]`)** |
| **Relevance Evaluation** | ❌ None | ✅ Structured Grade | ✅ Document Filter (`[IsREL]`) |
| **Hallucination Detection** | ❌ None | ❌ None | ✅ Grounding Check (`[IsSUP]`) |
| **Self-Correction** | ❌ None | ✅ Web Search Fallback | ✅ Answer Revision Loop |
| **Semantic Satisfaction** | ❌ None | ❌ None | ✅ Usefulness Grade (`[IsUSE]`) |
| **Query Optimization** | Static | Simple Rewriter | ✅ Bounded Query Rewriter Loop |

---

## 🎓 Master Playbook Summary

1. **Adaptive Retrieval**: Never waste retrieval on simple or parametric queries.
2. **Factuality Enforcement**: Use `check_grounding` to eliminate ungrounded hallucinations.
3. **Double-Loop Control**: Bounded retry caps prevent infinite execution loops in production environments.
""")
]

with open(f"{out_dir}/04_complete_self_rag_system.ipynb", "w") as f:
    json.dump(make_nb(nb4_cells), f, indent=2)

print("✅ Successfully built all 4 Self-RAG notebooks!")
