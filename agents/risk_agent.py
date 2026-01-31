from typing import Dict, Any
from app.agents.base_agent import BaseAgent


class RiskAgent(BaseAgent):
    name = "RiskAgent"
    role = "Identify and assess legal risks"

    def run(self, task_id: str, query: str, memory: Dict[str, Any]) -> Dict[str, Any]:
        """
        Perform legal risk analysis.

        Args:
            task_id: Unique task ID
            query: Legal document or scenario
            memory: Shared task memory

        Returns:
            Structured risk assessment
        """

        # --- Simulated risk reasoning ---
        risks = [
            {
                "risk": "Early termination penalty",
                "severity": "High",
                "impact": "Financial loss"
            },
            {
                "risk": "Ambiguous notice period",
                "severity": "Medium",
                "impact": "Legal dispute"
            }
        ]

        mitigation_suggestions = [
            "Define a clear notice period",
            "Cap termination penalties"
        ]

        result = {
            "agent": self.name,
            "analysis_type": "risk_assessment",
            "identified_risks": risks,
            "mitigation_suggestions": mitigation_suggestions,
            "summary": "Multiple high and medium severity risks detected."
        }

        return result
