from typing import Dict, Any
from app.memory.short_term import ShortTermMemory
from app.memory.long_term import LongTermMemory


class MemoryManager:
    """
    Central memory manager coordinating short-term and long-term memory.
    """

    def __init__(self):
        self.short_term = ShortTermMemory()
        self.long_term = LongTermMemory()

    # -------- Short-Term Memory --------

    def save_agent_output(self, task_id: str, agent_name: str, data: Dict[str, Any]):
        """
        Save agent output in short-term memory.
        """
        self.short_term.save(task_id, agent_name, data)

    def get_task_memory(self, task_id: str) -> Dict[str, Any]:
        """
        Retrieve all agent outputs for a task.
        """
        return self.short_term.get(task_id)

    def clear_task_memory(self, task_id: str):
        """
        Clear memory after task completion.
        """
        self.short_term.clear(task_id)

    # -------- Long-Term Memory --------

    def store_knowledge(self, text: str, metadata: dict = None):
        """
        Store reusable knowledge.
        """
        self.long_term.store(text, metadata)

    def retrieve_knowledge(self, query: str, top_k: int = 5):
        """
        Retrieve long-term knowledge.
        """
        return self.long_term.search(query, top_k)
