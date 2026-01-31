# from fastapi import APIRouter, HTTPException
# from app.core.orchestrator import Orchestrator

# router = APIRouter(prefix="/logs", tags=["Logs"])

# # NOTE: Using same orchestrator instance as tasks
# orchestrator = Orchestrator()


# @router.get("/{task_id}")
# def get_task_logs(task_id: str):
#     """
#     Retrieve execution logs for a task.
#     """
#     logs = orchestrator.logger.get_logs(task_id)

#     if not logs:
#         raise HTTPException(status_code=404, detail="No logs found for this task")

#     return {
#         "task_id": task_id,
#         "logs": logs
#     }


from fastapi import APIRouter, HTTPException
from app.core.container import orchestrator

router = APIRouter(prefix="/logs", tags=["Logs"])


@router.get("/{task_id}")
def get_task_logs(task_id: str):
    logs = orchestrator.logger.get_logs(task_id)

    if not logs:
        raise HTTPException(status_code=404, detail="No logs found")

    return {"task_id": task_id, "logs": logs}
