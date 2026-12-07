# YouTube Video Script: Enterprise Systems Integration, n8n & Browser-Use Agents

**Series**: The Forward Deployed Engineer (AI-Core)  
**Module 05**: Enterprise Integration Glue & Middleware  
**Topic 5.1**: Systems Integration, n8n & Browser-Use (When APIs Don't Exist)  
**Target Duration**: 15–18 Minutes  

---

## [00:00 - 02:45] The Two Halves of Enterprise Integration
- **Hook**: When AI hype meets enterprise reality, you quickly realize that 50% of your company's data is trapped in modern SaaS apps (Salesforce, HubSpot, Jira, Slack) with rich REST APIs. But the other 50% is trapped in 25-year-old legacy systems — SAP WebGUI, Oracle Forms, ancient banking intranets — where **no REST API exists**.
- **The Core Problem**: Traditional robotic process automation (UiPath / BluePrism) breaks every time a front-end developer shifts a button by 2 pixels. Polling APIs every 60 seconds burns rate limits.
- **The Modern Solution**: Today we build the complete enterprise glue pipeline:
  1. Low-code event-driven orchestration with **n8n & Webhooks**.
  2. Autonomous **Browser-Use & Computer-Use agents** that visually navigate and extract data from legacy portals without APIs!

---

## [02:45 - 06:15] Part 1: Event-Driven Webhooks & n8n Workflows
- **Polling vs Webhook Architecture**:
  - Why polling breaks at enterprise scale (stale state, 429 Too Many Requests).
  - Event pushes: Salesforce or Stripe emits a webhook -> n8n immediately catches the JSON payload.
- **Resilient Execution in n8n**:
  - Exponential backoff retry policies for downstream microservices.
  - Dead-Letter Queues (DLQ) for failed events to prevent data loss.
  - Feeding cleansed JSON into AI agent reasoning nodes.

---

## [06:15 - 10:45] Part 2: When APIs Don't Exist — The Browser-Use Frontier
- **The Computer-Use Revolution**:
  - Multimodal models (Claude 3.5 Sonnet / GPT-4o) understand web pages visually and structurally.
  - Running headless Chromium via Playwright in isolated Docker containers.
- **The Perception-Action Loop**:
  - Extracting the DOM accessibility tree and generating numbered tags (`[1] Input`, `[2] Submit`).
  - Action primitives: `type_text`, `click`, `scroll`, and `extract_table`.
- **Self-Healing Automation**:
  - Handling random enterprise alert modals (*"Mandatory password change in 5 days"*).
  - The agent reasons visually: detects the modal, clicks "Dismiss", and continues the workflow without human intervention!

---

## [10:45 - 15:00] Hands-on Lab: Driving the Legacy SAP Portal
- Walking through `day1_systems_integration_browser_use.ipynb`:
  - Setting up the `EnterpriseWebhookProcessor` with exponential backoff and DLQ.
  - Running the `BrowserUseAgent` against a simulated legacy ERP portal.
  - Observing the agent login, dismiss the surprise security alert, navigate to the invoice ledger, and extract the complete table into structured JSON.
  - Emitting an immutable SOC2 video audit trail log.

---

## [15:00 - 17:00] Enterprise Security & Recap
- Key takeaways: Sandboxed Docker execution, credential vault isolation (LLM never sees raw passwords), and video session recording.
- Next steps: Topic 5.2 Enterprise Auth Deep Dive (OAuth2 & mTLS).
