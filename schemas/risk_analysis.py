# app/schemas/risk_analysis.py

from pydantic import BaseModel, Field,field_validator
from typing import List, Optional
from base import BaseSchema

class RiskClause(BaseModel):
    title: str
    risk_level: str
    reason: str
    mitigation: Optional[str] = None


class RiskAnalysisInput(BaseSchema):
    contract_id: str
    clauses: List[RiskClause]
    domain: str = Field(default="legal")

    @field_validator("clauses")
    def ensure_clause_count(cls, v):
        if len(v) == 0:
            raise ValueError("At least one clause must be provided for risk analysis.")
        return v


class RiskAnalysisOutput(BaseSchema):
    contract_id: str
    overall_score: float = Field(..., ge=0.0, le=1.0)
    high_risk_clauses: List[str]
    recommendations: List[str]
