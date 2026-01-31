# from datetime import datetime
# from typing import Dict, Any, List


# class TraceLogger:
#     """
#     Central trace logger for task and agent execution.
#     """

#     def __init__(self):
#         self.logs: Dict[str, List[Dict[str, Any]]] = {}

#     def log(self, task_id: str, source: str, message: str):
#         """
#         Add a log entry.
#         """
#         entry = {
#             "timestamp": datetime.utcnow().isoformat(),
#             "source": source,
#             "message": message
#         }

#         if task_id not in self.logs:
#             self.logs[task_id] = []

#         self.logs[task_id].append(entry)

#     def get_logs(self, task_id: str):
#         """
#         Retrieve logs for a task.
#         """
#         return self.logs.get(task_id, [])


from datetime import datetime
from typing import Dict, Any
from app.db.mongo import log_collection


class TraceLogger:
    async def log(self, task_id: str, source: str, message: str):
        await log_collection.insert_one({
            "task_id": task_id,
            "timestamp": datetime.utcnow().isoformat(),
            "source": source,
            "message": message
        })

    async def get_logs(self, task_id: str):
        cursor = log_collection.find(
            {"task_id": task_id},
            {"_id": 0}
        )
        return [log async for log in cursor]
