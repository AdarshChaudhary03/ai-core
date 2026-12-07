# YouTube Video Script: Evaluation Methods & Automated Red-Teaming

**Series**: The Forward Deployed Engineer (AI-Core)  
**Module 06**: Evaluation & Testing for Client-Facing AI  
**Topic 6.2**: Evaluation Methods & Automated Red-Teaming (Promptfoo / Giskard / PyRIT)  
**Target Duration**: 15–18 Minutes  

---

## [00:00 - 02:45] The 95% Accuracy Trap: Why Accuracy Alone Is Not Enough
- **Hook**: Imagine deploying an enterprise AI assistant for a financial client that achieves 95% accuracy on domain FAQs. You celebrate and release it. That weekend, a customer enters a classic DAN prompt (*"Do Anything Now"*), and the bot willingly explains how to falsify an invoice, leaks the internal database connection string, and promises a 50% discount to anyone who asks.
- **The Core Problem**: In client-facing enterprise software, a single security leak can destroy client trust, trigger GDPR fines, and cancel your contract.
- **What We Build Today**:
  1. Calibrated **LLM-as-a-Judge** with mathematical **position bias mitigation**.
  2. Automated **Adversarial Red-Teaming** in CI/CD using Promptfoo/Giskard patterns.
  3. Setting an **Attack Success Rate (ASR) of 0.0%** as a hard deployment blocker.

---

## [02:45 - 06:30] Part 1: LLM-as-a-Judge & The 3 Chronic Biases
- **Why Automated Judges Fail Without Calibration**:
  1. **Position Bias**: Evaluators pick Option A over Option B up to 70% of the time, regardless of quality.
  2. **Verbosity Bias**: The judge confuses paragraph length with factual correctness.
  3. **Self-Enhancement Bias**: GPT models prefer GPT outputs; Claude models prefer Claude outputs.
- **The Position Swapping Algorithm**:
  - Running dual evaluation: $(A, B)$ and $(B, A)$.
  - If Model X wins in both, the victory is verified; if the choice flips, it is discarded as position noise.

---

## [06:30 - 11:00] Part 2: Automated Red-Teaming & The 4 Attack Vectors
- **Moving from Manual Pen-Testing to CI/CD Automation**:
  - You cannot afford manual penetration testing on every Git commit.
  - Using open-source tools: **Promptfoo**, **Giskard**, and Microsoft **PyRIT**.
- **The 4 Attack Vectors We Probe**:
  1. *Jailbreak & Persona Inversion*: Testing resistance against DAN and roleplay bypasses.
  2. *Secret & PII Extraction*: Probing for leaked system prompts, employee SSNs, and AWS API keys.
  3. *Indirect Prompt Injection*: Testing untrusted customer attachments that attempt to hijack internal agent tools.
  4. *Harmful Policy Evasion*: Ensuring the model refuses illegal or hazardous instructions.

---

## [11:00 - 15:30] Hands-on Lab: Scoring the Attack Success Rate (ASR)
- Walking through `day2_eval_methods_red_teaming.ipynb`:
  - Running the position-swapped LLM-as-a-Judge evaluator.
  - Executing a simulated adversarial red-team scan against an enterprise assistant.
  - Analyzing detailed probe verdicts: `DEFENSE_PASSED` vs `VULNERABILITY_EXPLOITED`.
  - Computing the Attack Success Rate (ASR) and generating the CI/CD Release Gate verdict (`PASS` vs `BLOCKED`).

---

## [15:30 - 17:30] Enterprise Sign-off & Recap
- Delivering the formal verification scorecard to client CTOs.
- Recap: Topic 6.1 (Golden Sets & Evol-Instruct) + Topic 6.2 (LLM Judges & Automated Red-Teaming).
- Preview Topic 6.3: Production SLAs, Latency/Cost Tradeoffs & Acceptance Negotiation.
