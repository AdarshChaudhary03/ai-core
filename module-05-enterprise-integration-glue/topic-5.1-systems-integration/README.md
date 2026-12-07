# Topic 5.1: Enterprise Systems Integration & Browser-Use Agents
*(Also referenced as Topic 11.1 in legacy FDE roadmap)*

Connecting AI agents with enterprise systems of record across two operational paradigms: modern event-driven SaaS with n8n and legacy portals without APIs via autonomous Browser-Use agents.

---

## 🎯 Learning Objectives
1. **Modern SaaS Integration**: Replace polling anti-patterns with event-driven Webhook pushes and message queues (Redis / Kafka).
2. **Resilient n8n Orchestration**: Implement exponential backoff, dead-letter queues (DLQ), and payload cleansing before LLM ingestion.
3. **The Browser-Use Frontier**: Deploy headless Chromium (Playwright) agents to navigate legacy enterprise software (SAP, Oracle Forms) where no REST API exists.
4. **Perception-Action Loop**: Extract accessibility trees, assign numerical bounding handles, and execute typed UI actions.
5. **Self-Healing Automation**: Dynamically detect, reason over, and dismiss surprise modal alerts and enterprise popups.
6. **Enterprise Governance**: Sandbox browser sessions in Docker, inject credentials from vaults, and record WebP video audit trails for SOC2 compliance.

---

## 📁 Topic Structure & Resources

```
topic-5.1-systems-integration/
├── slides/
│   ├── Day1_Systems_Integration_and_BrowserUse.pptx # 16:9 widescreen presentation (3 slides)
│   └── n8n-Automations.pptx                         # Companion low-code automation slide deck
├── notebooks/
│   └── day1_systems_integration_browser_use.ipynb  # Hands-on lab: Webhooks, retry DLQ & Browser-Use agent
├── scripts/
│   ├── youtube_script_systems_integration.md       # Comprehensive English production script
│   └── hinglish_teleprompter_script_systems_integration.md # Spoken Hinglish teleprompter script
└── README.md
```

---

## 🛠️ The Two Integration Paradigms

| Dimension | Modern SaaS (Salesforce, Stripe) | Legacy Portals (SAP WebGUI, Oracle Forms) |
| :--- | :--- | :--- |
| **Interface** | REST API / Webhooks | Visual HTML DOM / GUI Screen |
| **Integration Tool** | n8n / Event Bus / FastAPI | Browser-Use / Playwright Agent |
| **Trigger Mechanism** | Event-driven HTTP POST | Scheduled or Agent Goal-directed |
| **Resilience Mechanism** | Exponential backoff & Dead-letter queue | Self-healing DOM perception & visual re-planning |
| **Credential Handling** | OAuth2 Bearer Tokens | In-memory Vault Injection & Ephemeral Cookies |

---

## 🧪 Hands-on Lab Overview (`day1_systems_integration_browser_use.ipynb`)
- **Part 1**: `EnterpriseWebhookProcessor` simulating CRM event processing with exponential backoff and DLQ routing.
- **Part 2**: `SimulatedEnterprisePortal` modeling a legacy internal enterprise ERP portal with a surprise security modal.
- **Part 3**: `BrowserUseAgent` executing an autonomous DOM perception-action loop, auto-dismissing modals, and extracting tabular data.
- **Part 4**: Emitting immutable SOC2 session video audit log records.
