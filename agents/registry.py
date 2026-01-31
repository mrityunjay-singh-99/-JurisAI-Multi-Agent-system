from typing import Dict, Type
from app.agents.base_agent import BaseAgent
from app.agents.contract_agent import ContractAgent
from app.agents.case_agent import CaseAgent
from app.agents.risk_agent import RiskAgent


class AgentRegistry:
    """
    Central registry for all available agents.
    """

    def __init__(self):
        self._agents: Dict[str, BaseAgent] = {}

    def register(self, agent: BaseAgent):
        """
        Register a new agent.
        """
        self._agents[agent.name] = agent

    def get(self, agent_name: str) -> BaseAgent:
        """
        Retrieve agent by name.
        """
        return self._agents.get(agent_name)

    def list_agents(self):
        """
        List all registered agents.
        """
        return [
            {
                "name": agent.name,
                "role": agent.role
            }
            for agent in self._agents.values()
        ]


# ---- DEFAULT REGISTRY (Auto-loaded) ----
agent_registry = AgentRegistry()

agent_registry.register(ContractAgent())
agent_registry.register(CaseAgent())
agent_registry.register(RiskAgent())
