from fastapi import APIRouter
from app.core.container import task_manager
from app.schemas.task_schema import TaskCreateRequest, TaskDetail, TaskSummary

router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.post("", response_model=TaskDetail)
def create_task(request: TaskCreateRequest):
    return task_manager.create_task(request.query)


@router.get("", response_model=list[TaskSummary])
def list_tasks():
    return task_manager.list_tasks()
