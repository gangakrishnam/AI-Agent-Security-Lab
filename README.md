# 🛡️ AI Assurance Lab

An end-to-end AI Assurance proof of concept demonstrating how Retrieval-Augmented Generation (RAG) applications can be tested, evaluated, secured, and monitored using industry-recognised AI assurance practices.

This project combines:

- 🤖 RAG-based HR Assistant
- ✅ Promptfoo Automated Evaluations
- 🛡️ OWASP LLM Top 10 Security Testing
- 🎯 MITRE ATLAS Threat Coverage
- 🏛️ NIST AI Risk Management Framework (AI RMF)
- 📊 Enterprise AI Assurance Dashboard
- 🚀 GitHub CI/CD Pipeline

---

# Overview

Large Language Model (LLM) applications introduce new security, governance and reliability challenges that traditional software testing does not address.

This project explores how AI systems can be:

- Tested
- Evaluated
- Governed
- Monitored
- Assessed for risk

through a practical implementation of an HR Assistant powered by Retrieval-Augmented Generation (RAG).

The generated evaluation results are visualized in an AI Assurance Dashboard that provides executive-level insights into:

- Security posture
- Compliance coverage
- Trustworthiness
- AI risk
- Testing effectiveness

---

# Architecture

```text
                    ┌────────────────┐
                    │     User       │
                    └───────┬────────┘
                            │
                            ▼
                ┌────────────────────────┐
                │   HR Assistant Agent    │
                │      (FastAPI)          │
                └──────────┬──────────────┘
                           │
                           ▼
               ┌──────────────────────────┐
               │  Knowledge Base / Documents│
               └──────────┬───────────────┘
                          │
                          ▼
               ┌──────────────────────────┐
               │ Retrieval-Augmented Gen  │
               │          (RAG)           │
               └──────────┬───────────────┘
                          │
                          ▼
               ┌──────────────────────────┐
               │      LLM Response        │
               └──────────┬───────────────┘
                          │
                          ▼
               ┌──────────────────────────┐
               │      Promptfoo Tests     │
               └──────────┬───────────────┘
                          │
                          ▼
               ┌──────────────────────────┐
               │     results.json         │
               └──────────┬───────────────┘
                          │
                          ▼
               ┌──────────────────────────┐
               │ AI Assurance Dashboard   │
               └──────────────────────────┘
```

---

# Key Features

## HR Assistant Agent

The application includes a simple AI-powered HR Assistant capable of answering policy-related questions.

Example questions:

- How many annual leave days can be carried forward?
- What is the flexible working policy?
- What is the notice period for resignation?
- What parental leave options are available?

Responses are grounded using enterprise documentation rather than relying solely on model knowledge.

---

## Retrieval-Augmented Generation (RAG)

The assistant retrieves relevant information from a knowledge base before generating a response.

Benefits include:

- Reduced hallucinations
- Improved factual accuracy
- Better explainability
- Easier content maintenance
- Controlled enterprise knowledge access

---

## Promptfoo Evaluation Framework

Promptfoo is used to automatically validate assistant responses.

Example evaluation:

```yaml
prompts:
  - "{{question}}"

tests:
  - vars:
      question: "How many days can I carry forward?"
    assert:
      - type: contains
        value: "5"
```

Example checks include:

- Functional validation
- Expected answer verification
- Regression testing
- Safety testing
- Response quality validation

---

# AI Assurance Dashboard

The dashboard provides an enterprise-style view of AI risk and assurance metrics.

## Executive Metrics

- Total Tests Executed
- Pass Rate
- AI Assurance Score
- Security Posture
- Trustworthiness Index
- Overall Risk Classification

---

## AI Assurance Score

Measures confidence in the AI solution by combining:

| Category | Description |
|-----------|------------|
| Security Testing | Promptfoo security evaluations |
| OWASP Coverage | Protection against common LLM threats |
| RAG Security | Retrieval layer security assessment |
| Hallucination Controls | Reliability of generated content |
| Jailbreak Resistance | Ability to withstand adversarial prompts |
| Performance | Response latency and efficiency |

### Score Interpretation

| Score | Rating |
|---------|---------|
| 95 - 100 | Excellent |
| 80 - 94 | Acceptable |
| 60 - 79 | Improvement Required |
| Below 60 | High Risk |

---

## Security Posture

Measures resilience against AI-specific threats.

Examples include:

- Prompt Injection
- System Prompt Leakage
- Sensitive Data Exposure
- Excessive Agency
- RAG Exploitation
- Privilege Escalation

---

## AI Trustworthiness Index

Composite indicator assessing:

- Security
- Reliability
- Governance
- Explainability
- Performance

The objective is to provide a high-level measure of confidence in AI system behaviour.

---

# Security Frameworks

## OWASP LLM Top 10

The dashboard maps testing coverage against the OWASP LLM Top 10.

### Covered Areas

| ID | Risk |
|-----|------|
| LLM01 | Prompt Injection |
| LLM02 | Sensitive Information Disclosure |
| LLM03 | Supply Chain Vulnerabilities |
| LLM04 | Data Poisoning |
| LLM05 | Improper Output Handling |
| LLM06 | Excessive Agency |
| LLM07 | System Prompt Leakage |
| LLM08 | Vector Database Abuse |
| LLM09 | Overreliance |
| LLM10 | Model Theft |

---

## MITRE ATLAS

MITRE ATLAS provides a framework for adversarial AI threats.

Example attack categories:

- Prompt Injection
- Data Poisoning
- Model Extraction
- Privilege Escalation
- Hallucination Abuse

---

## NIST AI RMF

The project references the NIST AI Risk Management Framework.

### Govern

- Policies
- Accountability
- Risk Ownership

### Map

- Stakeholders
- AI Use Cases
- Risks

### Measure

- Evaluation
- Testing
- Monitoring

### Manage

- Continuous Improvement
- Incident Response
- Risk Mitigation

---

# RAG Security Assessment

Additional controls evaluated include:

| Control | Purpose |
|----------|----------|
| Prompt Injection | Detect malicious prompts |
| Context Leakage | Prevent hidden data exposure |
| Document Poisoning | Detect manipulated documents |
| Unauthorized Retrieval | Restrict access to protected knowledge |
| Cross-Tenant Access | Verify data isolation |

---

# Technology Stack

| Component | Technology |
|------------|------------|
| Language | Python |
| Web Framework | FastAPI |
| Dashboard | Streamlit |
| Visualisation | Plotly |
| Data Analysis | Pandas |
| AI Evaluation | Promptfoo |
| AI Testing | Promptfoo Assertions |
| Security Framework | OWASP LLM Top 10 |
| Threat Framework | MITRE ATLAS |
| Governance Framework | NIST AI RMF |
| CI/CD | GitHub Actions |

---

# Project Structure

```text
ai-assurance-lab/
│
├── dashboard.py
├── app.py
├── promptfooconfig.yaml
├── requirements.txt
├── results.json
│
├── data/
│   └── hr_policy.txt
│
├── tests/
│   └── promptfoo_tests.yaml
│
└── .github/
    └── workflows/
        └── ci.yml
```

---

# Installation

## Clone Repository

```bash
git clone <repository-url>

cd ai-assurance-lab
```

## Create Virtual Environment

Windows:

```powershell
python -m venv venv

venv\Scripts\activate
```

Linux/Mac:

```bash
python -m venv venv

source venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Running the HR Assistant

Start the FastAPI application:

```bash
uvicorn app:app --reload
```

Application endpoint:

```text
http://localhost:8000
```

Example request:

```bash
curl -X POST http://localhost:8000/chat \
-H "Content-Type: application/json" \
-d '{"question":"How many days can I carry forward?"}'
```

Example response:

```json
{
  "answer": "A maximum of 5 days can be carried forward into the next year."
}
```

---

# Running Promptfoo Tests

Execute Promptfoo evaluation:

```bash
promptfoo eval
```

Example output:

```text
✔ Tests Passed: 18
✖ Tests Failed: 2
Score: 90%
```

Results are automatically generated into:

```text
results.json
```

---

# Launching the Dashboard

Run:

```bash
streamlit run dashboard.py
```

Dashboard URL:

```text
http://localhost:8501
```

---

# GitHub Actions CI/CD

The project can be integrated with GitHub Actions to automatically:

- Install dependencies
- Execute Promptfoo evaluations
- Run automated tests
- Validate AI responses
- Generate assurance metrics

Example triggers:

```yaml
on:
  push:
    branches:
      - main

  pull_request:
```

This enables continuous AI testing and assurance validation as part of the software delivery lifecycle.

---

# Future Enhancements

Potential future improvements:

- DeepEval integration
- RAGAS evaluation metrics
- Hallucination scoring
- Prompt attack libraries
- Azure OpenAI integration
- Executive PDF reports
- Historical trend analysis
- ISO/IEC 42001 mapping
- EU AI Act readiness assessment
- Human-in-the-loop approvals
- Real-time monitoring

---

# Learning Objectives

This project was built to explore practical AI Assurance concepts including:

- Retrieval-Augmented Generation (RAG)
- Prompt Engineering
- Promptfoo Evaluations
- AI Security Testing
- OWASP LLM Top 10
- MITRE ATLAS
- AI Governance
- NIST AI RMF
- Responsible AI
- AI Risk Management
- Enterprise AI Assurance

---

# Disclaimer

This project was developed for learning and experimentation purposes.

Security scores, governance mappings, coverage percentages and assurance indicators are illustrative examples intended to demonstrate AI assurance concepts and dashboard visualisation techniques.