# Topic 2.4: Enterprise & Access-Controlled RAG
*(Also referenced as Topic 8.4 in legacy FDE roadmap)*

Enterprise-grade knowledge retrieval requires strict data privacy, multi-tenant boundaries, and compliance adherence (SOC2, HIPAA, GDPR). This topic details how to enforce zero-trust access control at the database layer.

---

## 🎯 Learning Objectives
1. **Zero-Trust RAG Security**: Understand why prompt-level security checks fail under jailbreaks and why pre-retrieval filtering is mandatory.
2. **Document-Level ACLs**: Define structured metadata schemas associating chunks with tenant IDs, user clearances, and role arrays.
3. **Pre-Retrieval vs Post-Retrieval**: Prevent pagination starvation and mathematically eliminate data leakage.
4. **Multi-Tenant Topologies**: Contrast shared indexes with metadata partitioning, namespace partitioning, and dedicated physical databases.
5. **Audit Trail & SOC2 Compliance**: Log structured queries, claims, and chunk access verdicts for forensic auditing.

---

## 📁 Topic Structure & Resources

```
topic-2.4-enterprise-and-access-controlled-rag/
├── slides/
│   └── Day4_Enterprise_Access_Controlled_RAG.pptx   # 16:9 widescreen presentation (3 slides)
├── notebooks/
│   └── day4_enterprise_rag.ipynb                   # Hands-on zero-cost lab with ACL filtering & jailbreak tests
├── scripts/
│   ├── youtube_script_enterprise_rag.md            # Comprehensive English production script
│   └── hinglish_teleprompter_script_enterprise_rag.md # Spoken Hinglish teleprompter script
└── README.md
```

---

## 🛡️ Key Architectural Principles

| Mechanism | Description | Security Level |
| :--- | :--- | :--- |
| **Prompt-Level Instruction** | Telling LLM: *"Only show if allowed"* | ❌ Zero (Trivially bypassed by jailbreaks) |
| **Post-Retrieval Filtering** | Fetch top-10, drop unauthorized chunks | ⚠️ Vulnerable to pagination starvation |
| **Pre-Retrieval Filtering** | Database prune before/during vector search | ✅ Mathematical zero-leakage guarantee |

---

## 🧪 Hands-on Lab Overview (`day4_enterprise_rag.ipynb`)
- Pydantic models for `UserIdentityToken` and `DocumentACL`.
- Multi-tenant corpus across multiple organizations and clearance tiers.
- In-memory vector store enforcing boolean pre-filtering.
- Scenario tests: Junior Developer vs C-Suite Executive vs External Tenant.
- Prompt injection red-teaming test verifying zero-leakage.
- Structured JSON audit logging for SOC2 compliance.
