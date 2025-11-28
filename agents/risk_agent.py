# app/agents/legal_research_agent.py
from app.services.llm_client import LLMClient
from app.utils.prompt_templates import risk_analysis_prompt

class RiskAnalysisAgent:
    def __init__(self):
        self.llm = LLMClient()

    def run(self, clauses: str):
        prompt = risk_analysis_prompt.invoke({"clauses": clauses})
        response = self.llm.run(prompt)
        return response.content
