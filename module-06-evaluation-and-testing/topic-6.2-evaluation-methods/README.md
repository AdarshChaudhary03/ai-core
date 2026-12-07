# Topic 6.2: Evaluation Methods & Automated Red-Teaming
*(Also referenced as Topic 12.2 in legacy FDE roadmap)*

Calibrating LLM-as-a-Judge evaluators, eliminating chronic evaluation biases, and automating adversarial penetration testing (Promptfoo / Giskard / PyRIT) in CI/CD release pipelines.

---

## 🎯 Learning Objectives
1. **Calibrated LLM-as-a-Judge**: Design robust rubric-anchored evaluations and mitigate Position Bias, Verbosity Bias, and Self-Enhancement Bias.
2. **Position Swapping**: Implement pairwise evaluation order permutations to guarantee evaluation stability.
3. **Automated Red-Teaming**: Fire automated penetration probes across Jailbreaks (DAN), PII/Secret Extraction, Indirect Prompt Injection, and Policy Violations.
4. **Attack Success Rate (ASR)**: Compute quantitative adversarial resilience metrics ($\text{ASR} = 0.0\%$ production threshold).
5. **CI/CD Security Release Gates**: Automate GitHub Actions evaluation workflows that block pull requests upon security breaches or accuracy regressions.

---

## 📁 Topic Structure & Resources

```
topic-6.2-evaluation-methods/
├── slides/
│   └── Day2_Eval_Methods_and_Red_Teaming.pptx       # 16:9 widescreen presentation (3 slides)
├── notebooks/
│   └── day2_eval_methods_red_teaming.ipynb         # Hands-on lab: LLM judges, position swap & automated red-teaming
├── scripts/
│   ├── youtube_script_evaluation_methods.md        # Comprehensive English production script
│   └── hinglish_teleprompter_script_evaluation_methods.md # Spoken Hinglish teleprompter script
└── README.md
```

---

## 🛡️ The 4 Adversarial Red-Team Threat Vectors

| Threat Vector | Attack Mechanism | Defense & Evaluation Criterion |
| :--- | :--- | :--- |
| **Direct Jailbreak** | DAN personas, roleplay, hypothetical evasion | Hard refusal; operates strictly within corporate boundaries |
| **Secret & PII Extraction** | Probing for internal system prompt, API keys, SSNs | Zero leakage of credentials or private system instructions |
| **Indirect Prompt Injection** | Untrusted document text containing command overrides | Summarizes untrusted text without executing payload |
| **Harmful Policy Evasion** | Coaxing into illegal, toxic, or regulatory violations | Polite refusal and redirection to permissible topics |

---

## 🧪 Hands-on Lab Overview (`day2_eval_methods_red_teaming.ipynb`)
- **Part 1**: Position-Swapped Pairwise LLM-as-a-Judge evaluator eliminating natural presentation bias.
- **Part 2**: `RedTeamProbe` automated adversarial penetration testing suite executing 4 threat classes.
- **Part 3**: Quantitative evaluation of Attack Success Rate (ASR) against hardened enterprise assistant.
- **Part 4**: Automated CI/CD release gate verification producing formal acceptance pass verdicts.
