# app/schemas/contract_review.py

from pydantic import BaseModel, Field, field_validator
from typing import List, Optional
from base import BaseSchema

class ContractReviewInput(BaseSchema):
    contract_id: str
    contract_text: str = Field(..., min_length=100, description="Full contract text must be at least 100 characters.")

    @field_validator("contract_text")
    def ensure_contains_legal_terms(cls, value):
        keywords = ["agreement", "party", "liability", "warranty", "termination"]
        if not any(word in value.lower() for word in keywords):
            raise ValueError("Contract must contain at least one standard legal keyword.")
        return value


class Clause(BaseModel):
    title: str
    text: str
    risk_level: str  # e.g., "low", "medium", "high"
    recommendation: Optional[str] = None


class ContractReviewOutput(BaseSchema):
    clauses: List[Clause]
    summary: str
    overall_risk: str
