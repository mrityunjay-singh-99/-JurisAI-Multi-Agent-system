from fastapi import FastAPI, BackgroundTasks, HTTPException
from dotenv import load_dotenv
import logging
import asyncio

from app.core.container import task_manager
from app.schemas.task_schema import TaskCreateRequest, TaskDetail
from app.schemas.agent_schema import AgentInfo
from app.memory.memory_store import MemoryStore

load_dotenv()

# ======================================================
# LOGGER CONFIG
# ======================================================
logger = logging.getLogger("agentx")
logger.setLevel(logging.INFO)
handler = logging.StreamHandler()
formatter = logging.Formatter("[%(asctime)s] [%(levelname)s] %(message)s")
handler.setFormatter(formatter)
logger.addHandler(handler)

# ======================================================
# APP INIT
# ======================================================
app = FastAPI(
    title="AgentX – Multi-Agent Legal Intelligence API",
    description="LLM-powered multi-agent orchestration framework",
    version="1.0.0",
)

memory = MemoryStore(default_ttl_seconds=3600)

# ======================================================
# TASK APIs
# ======================================================
@app.post("/tasks")
async def create_task(
    request: TaskCreateRequest,
    background_tasks: BackgroundTasks
):
    """
    Create a task and execute it asynchronously.
    """
    task = await task_manager.create_task(request.query)

    background_tasks.add_task(
        task_manager.run_task,
        task["task_id"]
    )

    logger.info(f"Task created: {task['task_id']}")
    return {
        "task_id": task["task_id"],
        "status": task["status"]
    }


@app.get("/tasks/{task_id}", response_model=TaskDetail)
async def get_task(task_id: str):
    """
    Get task status and result.
    """
    task = await task_manager.get_task(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

# ======================================================
# AGENT APIs
# ======================================================
@app.get("/agents", response_model=list[AgentInfo])
async def list_agents():
    """
    List available agents.
    """
    from app.agents.registry import agent_registry
    return agent_registry.list_agents()

# ======================================================
# LOG APIs
# ======================================================
@app.get("/logs/{task_id}")
async def get_logs(task_id: str):
    """
    Retrieve execution logs and conversation history.
    """
    logs = await task_manager.orchestrator.logger.get_logs(task_id)
    conversation = await memory.load_conversation(task_id)

    if not logs:
        raise HTTPException(status_code=404, detail="No logs found")

    return {
        "task_id": task_id,
        "logs": logs,
        "conversation": conversation
    }

# ======================================================
# ROOT
# ======================================================
@app.get("/")
async def root():
    return {"message": "AgentX API is running 🚀"}

# ======================================================
# BACKGROUND MEMORY CLEANUP
# ======================================================
async def clear_expired_memory_loop():
    while True:
        await asyncio.sleep(600)
        await memory.clear_expired_contexts()
        logger.info("Expired memory cleared")

@app.on_event("startup")
async def startup_event():
    asyncio.create_task(clear_expired_memory_loop())
    logger.info("Background memory cleanup started")
