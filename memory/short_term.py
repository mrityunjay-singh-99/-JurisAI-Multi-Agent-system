from typing import Dict, Any


class ShortTermMemory:
    """
    In-memory short-term storage for agent outputs per task.
    """

    def __init__(self):
        self._store: Dict[str, Dict[str, Any]] = {}

    def save(self, task_id: str, agent_name: str, data: Any):
        """
        Save agent output for a task.
        """
        if task_id not in self._store:
            self._store[task_id] = {}

        self._store[task_id][agent_name] = data

    def get(self, task_id: str) -> Dict[str, Any]:
        """
        Retrieve all agent outputs for a task.
        """
        return self._store.get(task_id, {})

    def clear(self, task_id: str):
        """
        Clear memory for a completed task.
        """
        if task_id in self._store:
            del self._store[task_id]
