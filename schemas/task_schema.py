from pydantic import BaseModel
from typing import List, Dict, Any


class TaskCreateRequest(BaseModel):
    """
    Request schema for creating a task.
    """
    query: str


class TaskSummary(BaseModel):
    """
    Lightweight task summary (for listing tasks).
    """
    task_id: str
    query: str
    agents_used: List[str]


class TaskDetail(BaseModel):
    """
    Full task response schema.
    """
    task_id: str
    query: str
    agents_used: List[str]
    final_output: Dict[str, Any]
    logs: List[Dict[str, Any]]
