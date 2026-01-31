# from typing import List


# def route_agents(query: str) -> List[str]:
#     """
#     Decide which agents should handle the task.
#     """

#     query_lower = query.lower()
#     selected_agents = []

#     if "contract" in query_lower or "agreement" in query_lower:
#         selected_agents.append("ContractAgent")

#     if "case" in query_lower or "precedent" in query_lower:
#         selected_agents.append("CaseAgent")

#     if "risk" in query_lower or "penalty" in query_lower:
#         selected_agents.append("RiskAgent")

#     # Default safety net
#     if not selected_agents:
#         selected_agents.append("ContractAgent")

#     return selected_agents

#=======================================================================
import json
from typing import List

from app.core.prompts.router_prompt import ROUTER_SYSTEM_PROMPT
from app.llm.openai_client import call_llm


def route_agents(query: str) -> List[str]:
    """
    Use LLM to decide which agents should handle the task.
    """

    response = call_llm(
        system_prompt=ROUTER_SYSTEM_PROMPT,
        user_prompt=query
    )

    try:
        agents = json.loads(response)
        return agents if isinstance(agents, list) else ["ContractAgent"]
    except Exception:
        return ["ContractAgent"]
