# Technical Specification & System Architecture: Self-Reflective Retrieval-Augmented Generation (Self-RAG)

This document outlines the production-grade system architecture, state-machine design, and implementation blueprints for a **Self-Reflective Retrieval-Augmented Generation (Self-RAG)** system built using **LangGraph**.

---

## 1. Architectural Overview & State Machine Flow

The Self-RAG architecture addresses the core flaws of traditional RAG (indiscriminate retrieval, blind trust in retrieved documents, and lack of self-verification) by modeling the RAG process as a **deterministic, self-reflective state machine**.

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
                  │            │             │ (Grounding/   │         │     │
                  │            │             │  Hallucination)         │     │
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

---

## 2. Graph State Definition

In LangGraph, the `GraphState` is passed between nodes, tracking variables and decisions throughout execution.

```python
from typing import List, TypedDict, Optional
from langchain_core.documents import Document

class GraphState(TypedDict):
    """
    Represents the complete state schema for our Self-RAG state machine.
    """
    question: str                      # Original question asked by the user
    retrieval_query: str               # Current optimized query for retrieving documents
    should_retrieve: bool              # Decision flag: True if external knowledge is needed
    docs: List[Document]               # All initially retrieved documents
    relevant_docs: List[Document]      # Filtered subset of strictly relevant documents
    context: str                       # Flattened text block of merged relevant documents
    generation: str                    # Current draft or revised answer generated by the LLM
    is_supported: str                  # Grounding status: "fully_supported", "partially_supported", "not_supported"
    is_useful: str                     # Satisfaction status: "useful", "not_useful"
    reason: str                        # Explanation of usefulness decision
    retries: int                       # Current retry count for revising answer (hallucination loop)
    rewrite_tries: int                 # Current retry count for query rewriting
```

---

## 3. Pydantic Schemas for Structured Output Grading

Self-RAG relies heavily on **structured LLM grading** at decision junctions. We enforce strict JSON schemas using Pydantic.

### 3.1 Routing Decision Scheme
Determines if the LLM's parametric general memory can confidently answer, or if external company documents are required.
```python
from pydantic import BaseModel, Field

class ShouldRetrieveSchema(BaseModel):
    should_retrieve: bool = Field(
        description="True if external domain-specific documents/citations are needed to answer reliably. False if it is a general question, explanation, or definition that can be confidently answered from parametric training data."
    )
```

### 3.2 Document Relevance Scheme
Evaluates each retrieved chunk individually to identify if it contains factually useful details for answering the query.
```python
class IsRelevantSchema(BaseModel):
    is_relevant: bool = Field(
        description="True if the document contains useful, contextually related information that contributes to answering the user's question. False if the document is noisy, irrelevant, or describes adjacent but unrelated facts."
    )
```

### 3.3 Grounding Status Scheme (Is Supported)
Checks if the generated draft response contains *any* hallucinated or fabricated claims outside the provided context.
```python
from typing import Literal

class IsSupportedSchema(BaseModel):
    grounding_status: Literal["fully_supported", "partially_supported", "not_supported"] = Field(
        description=(
            "fully_supported: All statements/facts in the response are directly traceable to the context.\n"
            "partially_supported: Some correct facts, but also includes ungrounded statements/hallucinations.\n"
            "not_supported: The response is completely fabricated and has zero support in the context."
        )
    )
    extracted_evidence: List[str] = Field(
        description="List of specific sentences or statements extracted from the context that directly justify the grounding decision."
    )
```

### 3.4 Usefulness Scheme (Is Useful)
Checks if the factually grounded answer actually answers the user's question, ensuring semantic alignment.
```python
class IsUsefulSchema(BaseModel):
    usefulness_status: Literal["useful", "not_useful"] = Field(
        description="useful if the generated response directly answers, clarifies, or solves the user's question. not_useful if the response deflects, fails to address the user's query, or says it cannot answer despite potential relevance."
    )
    usefulness_reason: str = Field(
        description="Concise logical reasoning explanation explaining why the answer is categorized as useful or not_useful."
    )
```

---

## 4. Node Definitions

### 4.1 Decide Retrieval Node
```python
def decide_retrieval(state: GraphState) -> dict:
    question = state["question"]
    
    system_prompt = (
        "You are an intelligent query router.\n"
        "Analyze the input query and decide if it requires domain-specific facts, policies, or organizational documents "
        "to be answered accurately (True), or if it can be reliably answered with general parametric knowledge (False)."
    )
    
    structured_llm = llm.with_structured_output(ShouldRetrieveSchema)
    response = structured_llm.invoke([
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": f"Query: {question}"}
    ])
    
    return {
        "should_retrieve": response.should_retrieve,
        "retrieval_query": question  # Initialize retrieval query
    }
```

### 4.2 Retrieve Node
```python
def retrieve(state: GraphState) -> dict:
    query = state["retrieval_query"]
    # Retrieve top documents from the vector database
    retrieved_docs = retriever.invoke(query)
    return {"docs": retrieved_docs}
```

### 4.3 Relevance Filter Node
```python
def filter_relevance(state: GraphState) -> dict:
    question = state["question"]
    docs = state["docs"]
    
    system_prompt = (
        "You are a strict document relevance grader.\n"
        "Evaluate the document chunk and determine if it has high contextual signal to help answer the user's question."
    )
    
    structured_llm = llm.with_structured_output(IsRelevantSchema)
    relevant_docs = []
    
    for doc in docs:
        response = structured_llm.invoke([
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"Question: {question}\nDocument: {doc.page_content}"}
        ])
        if response.is_relevant:
            relevant_docs.append(doc)
            
    # Compile text context from relevant documents
    context_str = "\n\n".join([d.page_content for d in relevant_docs])
    
    return {
        "relevant_docs": relevant_docs,
        "context": context_str
    }
```

### 4.4 Generate from Context Node
```python
def generate_from_context(state: GraphState) -> dict:
    question = state["question"]
    context = state["context"]
    
    system_prompt = (
        "You are a highly analytical RAG assistant.\n"
        "Synthesize an answer using ONLY the facts provided in the context.\n"
        "Do NOT speculate, assume, or pull in details from outside the text."
    )
    
    response = llm.invoke([
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"}
    ])
    
    return {"generation": response.content}
```

### 4.5 Direct Generation Node
```python
def direct_generation(state: GraphState) -> dict:
    question = state["question"]
    
    system_prompt = (
        "Answer the user's question using your general parametric knowledge.\n"
        "Since no external documents were retrieved, keep your response direct and clearly note if you are unsure."
    )
    
    response = llm.invoke([
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": f"Question: {question}"}
    ])
    
    return {"generation": response.content}
```

### 4.6 Grounding Check Node (Is Supported)
```python
def check_grounding(state: GraphState) -> dict:
    question = state["question"]
    generation = state["generation"]
    context = state["context"]
    
    system_prompt = (
        "You are an uncompromising fact-checking auditor.\n"
        "Analyze the provided context and the generated answer.\n"
        "Grade if the generated answer is fully supported, partially supported, or not supported by the context.\n"
        "Any claim not directly stated in the context must classify the response as partially or not supported."
    )
    
    structured_llm = llm.with_structured_output(IsSupportedSchema)
    response = structured_llm.invoke([
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": f"Context:\n{context}\n\nGenerated Answer:\n{generation}\n\nQuestion: {question}"}
    ])
    
    return {"is_supported": response.grounding_status}
```

### 4.7 Revise Answer Node
```python
def revise_answer(state: GraphState) -> dict:
    question = state["question"]
    generation = state["generation"]
    context = state["context"]
    retries = state.get("retries", 0)
    
    system_prompt = (
        "You are a strict, objective facts-only editor.\n"
        "Your task is to revise a draft answer. Compare it to the provided Context and remove any facts, "
        "assumptions, or embellishments that are NOT 100% grounded in the text.\n"
        "Do NOT add new ungrounded information. Output ONLY the strictly grounded revision."
    )
    
    response = llm.invoke([
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": f"Context:\n{context}\n\nDraft Answer:\n{generation}\n\nQuestion: {question}"}
    ])
    
    return {
        "generation": response.content,
        "retries": retries + 1
    }
```

### 4.8 Usefulness Node
```python
def check_usefulness(state: GraphState) -> dict:
    question = state["question"]
    generation = state["generation"]
    
    system_prompt = (
        "You are an alignment evaluator assessing semantic satisfaction.\n"
        "Check if the generated response directly and helpfully answers the user's specific question.\n"
        "If it avoids answering or tells the user 'No information found' when they asked a specific topic, "
        "classify it as not_useful."
    )
    
    structured_llm = llm.with_structured_output(IsUsefulSchema)
    response = structured_llm.invoke([
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": f"Question: {question}\n\nGenerated Response:\n{generation}"}
    ])
    
    return {
        "is_useful": response.usefulness_status,
        "reason": response.usefulness_reason
    }
```

### 4.9 Rewrite Query Node
```python
def rewrite_query(state: GraphState) -> dict:
    question = state["question"]
    current_query = state.get("retrieval_query", question)
    rewrite_tries = state.get("rewrite_tries", 0)
    
    system_prompt = (
        "You are an expert query optimizer for Vector/Semantic Database Search.\n"
        "Your task is to take a query that failed to return relevant/useful documents and rewrite it to "
        "enhance match rate over internal corporate PDF embeddings.\n"
        "Focus on core entities, and keywords, and keep it short. Avoid full sentence conversational fillers."
    )
    
    response = llm.invoke([
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": f"Original Question: {question}\nPrevious Query: {current_query}"}
    ])
    
    return {
        "retrieval_query": response.content,
        "rewrite_tries": rewrite_tries + 1
    }
```

### 4.10 No Relevant Docs Node (Fallback)
```python
def no_relevant_docs(state: GraphState) -> dict:
    return {"generation": "I'm sorry, I could not locate any relevant documents in the knowledge base to answer your question."}
```

---

## 5. Routing Logic (Conditional Edges)

### 5.1 Route After Retrieval Decision
```python
def route_after_retrieval_decision(state: GraphState) -> str:
    if state["should_retrieve"]:
        return "retrieve"
    return "direct_generation"
```

### 5.2 Route After Relevance Check
```python
def route_after_relevance(state: GraphState) -> str:
    if len(state["relevant_docs"]) > 0:
        return "generate_from_context"
    return "no_relevant_docs"
```

### 5.3 Route After Grounding Check
```python
def route_after_grounding_check(state: GraphState) -> str:
    status = state["is_supported"]
    retries = state.get("retries", 0)
    
    if status == "fully_supported":
        return "check_usefulness"
    
    if retries < 5:  # Absolute max retries to prevent looping forever
        return "revise_answer"
    else:
        # Fallback if revision cannot achieve full grounding
        return "check_usefulness"
```

### 5.4 Route After Usefulness Check
```python
def route_after_usefulness(state: GraphState) -> str:
    status = state["is_useful"]
    rewrite_tries = state.get("rewrite_tries", 0)
    
    if status == "useful":
        return "finalize"
    
    if rewrite_tries < 3:  # Absolute max query rewrites before terminating
        return "rewrite_query"
    else:
        return "finalize"
```

---

## 6. Graph Construction (LangGraph DSL Setup)

Below is the LangGraph blueprint stringing the entire Self-RAG architecture together.

```python
from langgraph.graph import StateGraph, END

# Initialize State Graph
workflow = StateGraph(GraphState)

# Define State Graph Nodes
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

# Set Entry Point
workflow.set_entry_point("decide_retrieval")

# Add Conditional Route After Retrieval Decision
workflow.add_conditional_edges(
    "decide_retrieval",
    route_after_retrieval_decision,
    {
        "retrieve": "retrieve",
        "direct_generation": "direct_generation"
    }
)

# Connect Direct Generation and Retrieve
workflow.add_edge("direct_generation", END)
workflow.add_edge("retrieve", "filter_relevance")

# Add Conditional Route After Document Relevance Filtering
workflow.add_conditional_edges(
    "filter_relevance",
    route_after_relevance,
    {
        "generate_from_context": "generate_from_context",
        "no_relevant_docs": "no_relevant_docs"
    }
)

# Connect Fallback node to END
workflow.add_edge("no_relevant_docs", END)

# Connect Context Generation to Grounding Check
workflow.add_edge("generate_from_context", "check_grounding")

# Add Grounding Check Conditional Loop
workflow.add_conditional_edges(
    "check_grounding",
    route_after_grounding_check,
    {
        "check_usefulness": "check_usefulness",
        "revise_answer": "revise_answer"
    }
)

# Connect Revised Answer node back to Grounding Check
workflow.add_edge("revise_answer", "check_grounding")

# Add Usefulness Evaluation Conditional Loop
workflow.add_conditional_edges(
    "check_usefulness",
    route_after_usefulness,
    {
        "finalize": END,
        "rewrite_query": "rewrite_query"
    }
)

# Connect Rewritten Query Node back to Retrieval
workflow.add_edge("rewrite_query", "retrieve")

# Compile the Workflow State Graph
app = workflow.compile()
```

---

## 7. Operational Best Practices for Production

1. **Structured Outputs are Essential**: Using unstructured parsing or string matching to evaluate state transitions will degrade reliability. Enforce schemas natively on the LLM via JSON mode or Tool Calling (`with_structured_output`).
2. **Defensive Looping Controls**: Set hard-capped counters for `retries` and `rewrite_tries`. In production, looping more than 3-5 times without reaching consensus is a sign of high noise. Terminate and return the best available draft with safety warnings instead.
3. **Embedding Model Alignment**: In the query rewriter node, prompt the LLM to specifically emit short, high-signal keyword queries rather than descriptive phrases to boost search matching in traditional cosine-similarity vector databases.
