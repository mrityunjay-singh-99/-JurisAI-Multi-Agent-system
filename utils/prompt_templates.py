# app/utils/prompt_templates.py
from langchain_core.prompts import ChatPromptTemplate

# Contract Review Prompt
contract_review_prompt = ChatPromptTemplate.from_messages([
    ("system", """
You are a legal contract analysis agent.
Analyze the contract and extract key clauses, obligations, and potential risks.
Return a structured summary:
- clauses
- risks (low/medium/high)
- recommendations
"""),
    ("human", "Contract Text:\n{contract_text}")
])

# Risk Analysis Prompt
risk_analysis_prompt = ChatPromptTemplate.from_messages([
    ("system", """
You are a legal risk scoring agent.
Given clause-level risks, generate:
{
  "overall_score": float (0 to 1),
  "high_risk_clauses": [],
  "recommendations": []
}
"""),
    ("human", "Input Clauses:\n{clauses}")
])
