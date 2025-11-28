# app/orchestrator/workflow_builder.py
from typing import Dict, Any
from langgraph.graph import Graph
from app.services.llm_client import LLMClient
from app.memory.memory_store import MemoryStore
from utils.prompt_templates import contract_review_prompt, risk_analysis_prompt
import logging

logger = logging.getLogger(__name__)

class WorkflowBuilder:
    """Builds and manages dynamic LangGraph workflows for AgentX."""

    def __init__(self):
        self.llm_client = LLMClient()
        self.memory_store = MemoryStore()

    def build_workflow(self, workflow_type: str) -> Graph:
        """
        Build a LangGraph workflow based on the type of legal task.
        Example: 'contract_review', 'risk_analysis', 'composite'
        """
        graph = Graph()

        if workflow_type == "contract_review":
            graph.add_node("contract_review", self.contract_review_agent)
            graph.set_entry_point("contract_review")

        elif workflow_type == "risk_analysis":
            graph.add_node("risk_analysis", self.risk_analysis_agent)
            graph.set_entry_point("risk_analysis")

        elif workflow_type == "composite":
            # Composite flow: ContractReviewAgent → RiskAnalysisAgent
            graph.add_node("contract_review", self.contract_review_agent)
            graph.add_node("risk_analysis", self.risk_analysis_agent)
            graph.add_edge("contract_review", "risk_analysis")
            graph.set_entry_point("contract_review")

        else:
            raise ValueError(f"Unknown workflow type: {workflow_type}")

        logger.info(f"Workflow '{workflow_type}' constructed successfully.")
        return graph

    # ---------------------- Agent Node Functions ----------------------

    async def contract_review_agent(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """
        Contract Review Agent:
        - Extracts clauses and identifies risk levels.
        - Stores intermediate context in memory.
        """
        contract_text = state["input_data"].get("contract_text", "")
        if not contract_text:
            raise ValueError("Missing contract text for review.")

        system_prompt = "You are a Contract Review Agent specializing in clause risk analysis."
        user_prompt = contract_review_prompt.format(contract_text=contract_text)

        response = await self.llm_client.generate_response(system_prompt, user_prompt)

        self.memory_store.save_context("contract_review", {"contract_analysis": response})
        logger.info("[AgentX] Contract review completed.")
        return {"review_output": response}

    async def risk_analysis_agent(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """
        Risk Analysis Agent:
        - Calculates overall risk score based on clause-level results.
        - Returns a structured JSON risk report.
        """
        review_output = state.get("review_output", "")
        if not review_output:
            raise ValueError("Missing contract review data for risk analysis.")

        system_prompt = "You are a Risk Analysis Agent evaluating legal contract risk."
        user_prompt = risk_analysis_prompt.format(clauses=review_output)

        response = await self.llm_client.generate_response(system_prompt, user_prompt)

        self.memory_store.save_context("risk_analysis", {"risk_summary": response})
        logger.info("[AgentX] Risk analysis completed.")
        return {"final_output": response}

    # ---------------------- Workflow Executor ----------------------

    async def run_workflow(self, workflow_type: str, task_request: Dict[str, Any]) -> Dict[str, Any]:
        """
        Dynamically builds and executes the workflow based on the type.
        """
        graph = self.build_workflow(workflow_type)
        state = {"input_data": task_request}
        logger.info(f"Executing workflow type: {workflow_type}")
        result = await graph.execute(state)
        return result
