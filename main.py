from datetime import datetime, timezone
from typing import Literal, Optional
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(title="Titan Foundry | Regulated Banking Agentic Workbench", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

KNOWLEDGE_GRAPH = {
    "commercial_loan": {
        "regulatory_context": [
            "12 CFR § 202.9 (Reg B): Adverse action or counteroffer notices must cite specific, verifiable credit factors within 30 days.",
            "OCC Comptroller's Handbook (Commercial Real Estate Lending): Debt Service Coverage Ratio (DSCR) < 1.20x requires documented cash-flow mitigants."
        ],
        "institutional_context": [
            "First Horizon Commercial Credit Policy v4.2 (§ 3.1): Loans > $250,000 with DSCR between 1.10x and 1.19x require Senior Credit Officer sign-off.",
            "Collateral Rule § 3.4: Appraisals older than 180 days must be flagged for desktop re-valuation prior to commitment."
        ],
        "routed_model": "Titan-Banking-Reasoning-8B (Regulated SLM)",
        "ragas_faithfulness": 0.97,
        "ragas_context_precision": 0.95,
        "assurance_score": 98.4,
        "requires_hitl": True,
        "hitl_reason": "Principal ($420,000) exceeds $250,000 automated threshold and DSCR is 1.14x (< 1.20x).",
        "recommended_action": "Conditional Approval Pending Senior Credit Officer Sign-Off & Updated Appraisal."
    },
    "bsa_aml": {
        "regulatory_context": [
            "31 CFR § 1020.320 (BSA/AML): Suspicious Activity Reports (SAR) required within 30 calendar days for structured transactions >= $5,000.",
            "FinCEN Advisory FIN-2024-A002: Rapid sequential cash deposits just below $10,000 CTR threshold across multiple branches indicate structuring."
        ],
        "institutional_context": [
            "BSA Compliance SOP § 7.2: Automated agents are strictly prohibited from filing SARs or freezing accounts without Chief Compliance Officer (CCO) authorization.",
            "Escalation SLA: High-risk structuring alerts must be queued for human investigator review within 4 business hours."
        ],
        "routed_model": "Titan-Compliance-Reasoning-8B (Zero-Retention Enclave)",
        "ragas_faithfulness": 0.99,
        "ragas_context_precision": 0.96,
        "assurance_score": 99.1,
        "requires_hitl": True,
        "hitl_reason": "Regulatory enforcement action (SAR draft / account restriction) requires mandatory CCO human-in-the-loop gate.",
        "recommended_action": "Generate Draft SAR Narrative & Place in CCO Review Queue (No Autonomous Account Freeze)."
    },
    "wire_limit_check": {
        "regulatory_context": [
            "UCC Article 4A & Reg J: Wire transfers require verified dual-control authentication for commercial treasury accounts."
        ],
        "institutional_context": [
            "Treasury Ops Policy § 2.0: Domestic wires <= $25,000 for Tier-1 verified corporate clients with matching callback token execute automatically."
        ],
        "routed_model": "Deterministic Rule Engine + Titan-Banking-8B Verifier",
        "ragas_faithfulness": 0.98,
        "ragas_context_precision": 0.97,
        "assurance_score": 99.6,
        "requires_hitl": False,
        "hitl_reason": "Within autonomous policy bounds ($18,500 <= $25,000; callback token verified).",
        "recommended_action": "Auto-Approve & Release Domestic Fedwire Batch #4092."
    }
}

class EvaluationRequest(BaseModel):
    scenario: Literal["commercial_loan", "bsa_aml", "wire_limit_check"]
    operator_role: Literal["Loan Analyst", "Compliance Officer", "VP Credit"]
    custom_note: Optional[str] = Field(default="", max_length=500)

@app.post("/api/evaluate")
def evaluate_workflow(req: EvaluationRequest):
    data = KNOWLEDGE_GRAPH.get(req.scenario)
    if not data:
        raise HTTPException(status_code=404, detail="Scenario not found")
    return {
        "audit_id": f"AUD-{int(datetime.now(timezone.utc).timestamp())}",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "operator_role": req.operator_role,
        "clearance_verified": True,
        **data
    }
