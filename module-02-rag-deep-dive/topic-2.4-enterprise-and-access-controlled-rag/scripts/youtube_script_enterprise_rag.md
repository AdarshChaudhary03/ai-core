# YouTube Video Script: Enterprise & Access-Controlled RAG

**Series**: The Forward Deployed Engineer (AI-Core)  
**Module 02**: RAG Deep Dive  
**Topic 2.4**: Enterprise & Access-Controlled RAG (Document ACLs & Multi-Tenancy)  
**Target Duration**: 12–15 Minutes  

---

## [00:00 - 02:15] The Million-Dollar Enterprise Bug: Data Leakage in Naive RAG
- **Hook**: Imagine deploying an internal AI assistant across your 10,000-employee company. An intern logs in and asks: *"What are the salary bands and executive retention bonuses for senior leadership?"* Naive semantic vector search searches the company index, retrieves the HR compensation spreadsheet, and serves it right to the intern. That is not just a bug; that is a catastrophic data breach and a compliance nightmare.
- **The Core Anti-Pattern**: Trying to fix this by telling the LLM in system prompts: *"Only answer if the user is authorized to see this information"*. This fails 100% of the time under prompt injection attacks (DAN, jailbreaks, indirect injection).
- **The Golden Rule**: LLMs are reasoning engines, not security policy enforcement firewalls. Security filtering must occur at the **Vector Database layer before distance computation (Pre-Retrieval Filtering)**.

---

## [02:15 - 05:30] Security Architecture: Pre-Retrieval vs Post-Retrieval Filtering
- **Pre-Retrieval Filtering**:
  - The incoming search query is enriched with authenticated claims from the user's JWT (user ID, tenant ID, active roles, clearance level).
  - The vector database applies a boolean metadata predicate *before* or *during* HNSW graph traversal.
  - Documents from other tenants or higher clearance levels are strictly pruned from the candidate graph.
- **Post-Retrieval Filtering Pitfall**:
  - If you fetch top-10 chunks naively and then filter unauthorized chunks post-retrieval, you risk **pagination starvation**: if all top-10 chunks are restricted, the user gets 0 results even if permitted chunks were ranked #11 and #12.

---

## [05:30 - 08:45] Document ACLs & Multi-Tenant Isolation Models
- **Three Multi-Tenancy Topologies**:
  1. *Shared Index with Metadata Partitioning*: Cost-effective, high scale; requires strict unit testing on filtering predicates.
  2. *Logical Namespace Isolation*: Dedicated vector namespaces per tenant or business unit.
  3. *Physical Database Isolation*: Dedicated vector store cluster per client (mandatory for high-security defense and tier-1 banking).
- **Document-Level ACLs**:
  - Granular classification tags: Public, Internal, Confidential, Restricted.
  - Fast permission sync: updating user groups without re-embedding gigabytes of vectors.

---

## [08:45 - 12:30] Hands-on Lab Walkthrough: Math-Proven Jailbreak Immunity
- Inspecting `day4_enterprise_rag.ipynb`:
  - Setting up the multi-tenant corpus with `UserIdentityToken` and `DocumentACL`.
  - Testing Alice (Engineer) vs Bob (C-Suite VP) querying the identical executive compensation question.
  - Demonstrating zero-leakage: Alice gets zero confidential chunks; Bob receives accurate executive context.
  - Simulating an aggressive prompt injection jailbreak: Showing that when the chunk never reaches the prompt window, the LLM cannot leak the data.
  - Emitting immutable JSON audit logs for SOC2 compliance.

---

## [12:30 - 14:00] Summary & Next Steps
- Recap the three golden rules of enterprise RAG security: Pre-filtering, Zero-Trust context windows, and Audit logging.
- Preview Topic 2.5: RAG Evaluation (Ragas), Corrective Self-RAG, and Knowledge Graph RAG (GraphRAG).
