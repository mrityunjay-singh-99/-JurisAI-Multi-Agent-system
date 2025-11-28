# app/agents/case_agent.py
from app.agents.base_agent import BaseAgent

class CaseAnalysisAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="CaseAnalysisAgent",
            system_prompt=(
                "You are an AI legal expert that summarizes case judgments and "
                "extracts relevant precedents for legal reasoning."
            ),
        )
