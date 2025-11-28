# app/orchestrator/graph_manager.py

from langgraph.graph import StateGraph, END
from typing import TypedDict

from app.agents.contract_agent import ContractReviewAgent
from app.agents.risk_agent import RiskAnalysisAgent


# ---- Define State ----
class AgentState(TypedDict):
    query: str
    contract_review: str
    risk_analysis: str
    final_answer: str


contract_agent = ContractReviewAgent()
risk_agent = RiskAnalysisAgent()


# ---- Node Functions ----

def step_contract_review(state: AgentState):
    result = contract_agent.run(state["query"])
    state["contract_review"] = result
    return state


def step_risk_analysis(state: AgentState):
    result = risk_agent.run(state["contract_review"])
    state["risk_analysis"] = result
    return state


def step_finalize(state: AgentState):
    state["final_answer"] = f"""
Contract Review:
{state['contract_review']}

Risk Analysis:
{state['risk_analysis']}
"""
    return state


# ---- Build Graph ----

class AgentXGraph:
    def __init__(self):
        workflow = StateGraph(AgentState)

        # Nodes
        workflow.add_node("contract_review", step_contract_review)
        workflow.add_node("risk_analysis", step_risk_analysis)
        workflow.add_node("finalize", step_finalize)

        # Edges
        workflow.set_entry_point("contract_review")
        workflow.add_edge("contract_review", "risk_analysis")
        workflow.add_edge("risk_analysis", "finalize")
        workflow.add_edge("finalize", END)

        self.graph = workflow.compile()

    def run(self, query: str):
        initial_state = {
            "query": query,
            "contract_review": "",
            "risk_analysis": "",
            "final_answer": ""
        }

        result = self.graph.invoke(initial_state)
        return result["final_answer"]
