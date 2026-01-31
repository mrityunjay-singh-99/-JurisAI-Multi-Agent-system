# from typing import Dict, Any
# from uuid import uuid4

# from app.core.orchestrator import Orchestrator


# class TaskManager:
#     """
#     Manages task lifecycle: creation, execution, and retrieval.
#     """

#     def __init__(self):
#         self.orchestrator = Orchestrator()
#         self.tasks: Dict[str, Dict[str, Any]] = {}

#     def create_task(self, query: str) -> Dict[str, Any]:
#         """
#         Create and execute a new task.
#         """
#         task_id = str(uuid4())

#         result = self.orchestrator.run(query)

#         task_data = {
#             "task_id": result["task_id"],
#             "query": query,
#             "agents_used": result["agents_used"],
#             "final_output": result["final_output"],
#             "logs": result["logs"]
#         }

#         self.tasks[task_id] = task_data
#         return task_data

#     def get_task(self, task_id: str) -> Dict[str, Any] | None:
#         """
#         Retrieve a completed task.
#         """
#         return self.tasks.get(task_id)

#     def list_tasks(self):
#         """
#         List all tasks (summary view).
#         """
#         return [
#             {
#                 "task_id": task["task_id"],
#                 "query": task["query"],
#                 "agents_used": task["agents_used"]
#             }
#             for task in self.tasks.values()
#         ]
#================================

from typing import Dict, Any
from uuid import uuid4
from enum import Enum

from app.core.orchestrator import Orchestrator
from app.db.mongo import task_collection


class TaskStatus(str, Enum):
    PENDING = "PENDING"
    RUNNING = "RUNNING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"


class TaskManager:
    def __init__(self, orchestrator: Orchestrator):
        self.orchestrator = orchestrator

    async def create_task(self, query: str) -> Dict[str, Any]:
        task_id = str(uuid4())

        task = {
            "task_id": task_id,
            "query": query,
            "status": TaskStatus.PENDING,
            "agents_used": [],
            "final_output": None,
        }

        await task_collection.insert_one(task)
        return task

    async def run_task(self, task_id: str):
        try:
            await task_collection.update_one(
                {"task_id": task_id},
                {"$set": {"status": TaskStatus.RUNNING}}
            )

            task = await task_collection.find_one({"task_id": task_id})

            result = self.orchestrator.run(task["query"])

            await task_collection.update_one(
                {"task_id": task_id},
                {"$set": {
                    "status": TaskStatus.COMPLETED,
                    "agents_used": result["agents_used"],
                    "final_output": result["final_output"]
                }}
            )

        except Exception as e:
            await task_collection.update_one(
                {"task_id": task_id},
                {"$set": {
                    "status": TaskStatus.FAILED,
                    "error": str(e)
                }}
            )

    async def get_task(self, task_id: str):
        return await task_collection.find_one(
            {"task_id": task_id},
            {"_id": 0}
        )
