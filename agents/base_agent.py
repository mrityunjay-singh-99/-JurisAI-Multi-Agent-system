from abc import ABC, abstractmethod
from typing import Dict, Any


class BaseAgent(ABC):
    """
    Abstract base class for all agents.
    Every agent must implement run().
    """

    name: str = "BaseAgent"
    role: str = "Generic Agent"

    def __init__(self):
        self.description = ""

    @abstractmethod
    def run(self, task_id: str, query: str, memory: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute agent logic.

        Args:
            task_id: Unique task identifier
            query: User input
            memory: Shared task memory

        Returns:
            Dictionary output of agent execution
        """
        pass
