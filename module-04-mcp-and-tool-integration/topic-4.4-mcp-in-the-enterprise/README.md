# Topic 4.4: MCP in the Enterprise: Architecture & Governance
*(Also referenced as Topic 10.4 in legacy FDE roadmap)*

Deploying Anthropic's Model Context Protocol (MCP) in enterprise production environments with cloud transports, reverse proxy gateways, RBAC scoping, and human-in-the-loop confirmation gates.

---

## 🎯 Learning Objectives
1. **MCP vs REST Tradeoffs**: Understand why standardized JSON-RPC 2.0 primitives (Tools, Resources, Prompts) reduce maintenance compared to custom REST wrappers.
2. **Cloud Transports (Remote SSE)**: Transition from local `stdio` process pipes to distributed Server-Sent Events (SSE) over HTTP in Kubernetes.
3. **API Gateway Security**: Enforce mTLS, OAuth2 token authentication, rate limiting, and parameter sanitization.
4. **Tool Sandboxing & Human Approval**: Categorize tools into read-only vs destructive, pausing high-risk operations for dual-control human authorization.
5. **Immutable Audit Trails**: Produce structured JSON-RPC execution logs for SOC2 Type II, HIPAA, and ISO 27001 compliance.

---

## 📁 Topic Structure & Resources

```
topic-4.4-mcp-in-the-enterprise/
├── slides/
│   └── Day4_Enterprise_MCP_Architecture.pptx        # 16:9 widescreen presentation (3 slides)
├── notebooks/
│   └── day4_enterprise_mcp.ipynb                   # Hands-on zero-cost lab: Remote SSE, Gateway RBAC & approval gates
├── scripts/
│   ├── youtube_script_enterprise_mcp.md            # Comprehensive English production script
│   └── hinglish_teleprompter_script_enterprise_mcp.md # Spoken Hinglish teleprompter script
└── README.md
```

---

## 🛡️ Enterprise MCP Architecture Overview

```mermaid
flowchart LR
    subgraph Client["Agent Clients"]
        A1["Cursor / Claude Desktop"]
        A2["Custom Python Agent"]
    end

    subgraph Gateway["Enterprise API Gateway"]
        GW["Traefik / Envoy / Kong<br/>(TLS Term, JWT Auth, Rate Limits, Sanitizer)"]
    end

    subgraph MCPCluster["Kubernetes MCP Pods (Remote SSE)"]
        S1["CRM Tools Pod<br/>(Read-Only / Safe)"]
        S2["Billing Tools Pod<br/>(Internal)"]
        S3["Treasury Tools Pod<br/>(Destructive / Approval Gate)"]
    end

    Client -->|SSE over HTTPS| GW
    GW -->|mTLS / JSON-RPC 2.0| MCPCluster
    S3 -.->|High-Risk Event| Slack["Slack / UI Human Approval"]
```

---

## 🧪 Hands-on Lab Overview (`day4_enterprise_mcp.ipynb`)
- **MCP Schemas**: `ToolDefinition`, `MCPRequest`, `MCPResponse`.
- **Enterprise Tool Registry**: Categorizing tools with role scopes and destructiveness flags.
- **Gateway Reverse Proxy**: Token decoding, call rate-limiting, and input attack sanitization.
- **Role-Based Tool Discovery**: Pruning sensitive tools from discovery based on caller roles.
- **Human-in-the-Loop Confirmation Gate**: Pausing high-risk financial calls until authorized.
- **Compliance Audit Logging**: Recording execution duration, timestamps, and reviewer IDs.
