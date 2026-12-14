# Titan Foundry — Regulated Banking Agentic Workbench

**Author:** Lindsey Jackson • [6.93 Studio](https://www.linkedin.com/in/lindsey-jackson-6point93)  
**Purpose:** Forward Deployed Engineer (Applied AI Focus) domain prototype demonstrating governed agentic workflows for regulated financial institutions.

---

## Architecture Overview

Regulated banks and credit unions cannot deploy unconstrained frontier LLMs directly against lending, BSA/AML compliance, or treasury operations. This prototype models a deterministic governance layer built around three core architectural pillars:

### 1. Dual-Context Knowledge Graph
Every workflow query retrieves context simultaneously across two isolated knowledge layers before generating an action recommendation:
* **Banking Regulatory Graph (Federal / OCC / FinCEN / Reg B):** Encodes statutory rules, federal thresholds (e.g., `12 CFR § 202.9` adverse action rules, `31 CFR § 1020.320` SAR filing windows, and `UCC Article 4A` wire controls).
* **Institutional Knowledge Graph (Internal Bank SOPs):** Layers institution-specific underwriting limits, credit policy versions, appraisal age rules, and escalation SLAs over federal statutes so agent decisions strictly honor local risk appetite.

### 2. RAGAS Faithfulness & Deterministic Assurance Gate
Rather than trusting raw LLM outputs, every response passes through a deterministic policy and evaluation gate before reaching an operator:
* **Domain Model Routing:** Routes high-compliance queries to specialized banking reasoning models (`Titan-Banking-Reasoning-8B` / `Titan-Compliance-Reasoning-8B` inside a zero-retention enclave) or deterministic rule engines.
* **RAGAS Evaluation Telemetry:** Evaluates **Faithfulness** (`0.97–0.99`) and **Context Precision** (`0.95–0.97`) alongside an overall **Assurance Score** (`98.4%–99.6%`) to prevent unsupported extrapolations or policy hallucinations.

### 3. Human-in-the-Loop (HITL) Governance & Immutable Audit Trail
High-impact financial actions are enforced by clearance-aware escalation gates and logged in a tamper-evident JSON audit trail:
* **Role-Based Clearance & Escalation:** Evaluates operator role (`Loan Analyst`, `Compliance Officer`, `VP Credit`) against policy thresholds. Routine, verified transactions within policy bounds (`<= $25,000` domestic Fedwire with valid callback token) execute autonomously, while exceptions (`> $250,000` commercial loan with `1.14x` DSCR or BSA/AML SAR triggers) automatically halt for human attestation.
* **Immutable JSON Audit Record:** Every evaluation and sign-off generates a structured JSON payload capturing `audit_id`, `timestamp_utc`, `operator_role`, `routed_model`, `ragas_metrics`, and attestation state (`PENDING_HUMAN_ATTESTATION` → `ATTESTED_AND_COMMITTED`).

---

## Quick Start

### Option A: Standalone Frontend (Instant Preview / Vercel)
Open `index.html` directly in any browser or deploy the repository root to Vercel. All three banking scenarios (**Commercial Loan Exception**, **BSA/AML Structuring Triage**, and **Autonomous Fedwire Release**) run interactively client-side.

### Option B: Python FastAPI Backend
```bash
pip install fastapi uvicorn pydantic
uvicorn main:app --reload --port 8000
