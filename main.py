# app/main.py

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from uuid import uuid4
from typing import Optional, Dict, List
from datetime import datetime, timezone
import asyncio
import logging
from dotenv import load_dotenv

from app.memory.memory_store import MemoryStore
from app.orchestrator.graph_manager import AgentXGraph

load_dotenv()

# ==================================================================
# LOGGER CONFIG
# ==================================================================
logger = logging.getLogger("agentx")
logger.setLevel(logging.INFO)
handler = logging.StreamHandler()
formatter = logging.Formatter("[%(asctime)s] [%(levelname)s] %(message)s")
handler.setFormatter(formatter)
logger.addHandler(handler)

# ==================================================================
# APP INIT
# ==================================================================
app = FastAPI(
    title="AgentX - Multi-Agent Framework API",
    description="API interface for legal multi-agent orchestration",
    version="1.0.0",
)

memory = MemoryStore(default_ttl_seconds=3600)  # 1-hour TTL

# ==================================================================
# DATA MODELS
# ==================================================================
class TaskRequest(BaseModel):
    query: str
    agent_id: Optional[str] = None


class AgentRegisterRequest(BaseModel):
    name: str
    expertise: str


class Task(BaseModel):
    id: str
    query: str
    status: str
    agent_id: Optional[str]
    result: Optional[str] = None


class Agent(BaseModel):
    id: str
    name: str
    expertise: str


# ==================================================================
# IN-MEMORY DATA STORES
# ==================================================================
TASKS: Dict[str, Task] = {}
AGENTS: Dict[str, Agent] = {}
LOGS: Dict[str, List[str]] = {}


# ==================================================================
# ENDPOINTS
# ==================================================================

@app.post("/tasks", response_model=Task)
async def submit_task(task: TaskRequest):
    """Submit a new legal task and run multi-agent orchestration."""
    task_id = str(uuid4())
    new_task = Task(
        id=task_id,
        query=task.query,
        status="processing",
        agent_id=task.agent_id
    )
    TASKS[task_id] = new_task
    LOGS[task_id] = [f"[{datetime.now(timezone.utc).isoformat()}] Task created: {task.query}"]

    # Save context & conversation
    await memory.save_context(task_id, {"query": task.query})
    await memory.add_message(task_id, role="user", message=task.query)

    try:
        orchestrator = AgentXGraph()
        # Assuming `run` is async
        result = await orchestrator.run(task.query, task_id=task_id)

        # Update task
        TASKS[task_id].status = "completed"
        TASKS[task_id].result = result

        # Save agent response
        await memory.add_message(task_id, role="agent", message=result)
        LOGS[task_id].append(f"[{datetime.now(timezone.utc).isoformat()}] Task completed successfully.")

        logger.info(f"Task {task_id} completed.")
        return TASKS[task_id]

    except Exception as e:
        TASKS[task_id].status = "failed"
        LOGS[task_id].append(f"[{datetime.now(timezone.utc).isoformat()}] Error: {str(e)}")
        logger.error(f"Task {task_id} failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/tasks/{task_id}", response_model=Task)
async def get_task(task_id: str):
    """Retrieve task status and result."""
    if task_id not in TASKS:
        raise HTTPException(status_code=404, detail="Task not found")
    return TASKS[task_id]


@app.get("/agents")
async def list_agents():
    """List all registered agents."""
    return list(AGENTS.values())


@app.post("/agents", response_model=Agent)
async def register_agent(req: AgentRegisterRequest):
    """Register a new agent."""
    agent_id = str(uuid4())
    new_agent = Agent(
        id=agent_id,
        name=req.name,
        expertise=req.expertise
    )
    AGENTS[agent_id] = new_agent
    logger.info(f"Agent registered: {agent_id} - {req.name}")
    return new_agent


@app.get("/logs/{task_id}")
async def get_logs(task_id: str):
    """Retrieve task logs and conversation history."""
    if task_id not in LOGS:
        raise HTTPException(status_code=404, detail="No logs for this task")

    conversation = await memory.load_conversation(task_id)
    return {
        "task_id": task_id,
        "logs": LOGS[task_id],
        "conversation": conversation
    }


@app.get("/")
async def root():
    return {"message": "AgentX API is running 🚀"}


# ==================================================================
# BACKGROUND TASK: Clear expired memory
# ==================================================================
async def clear_expired_memory_loop():
    while True:
        await asyncio.sleep(600)  # every 10 minutes
        await memory.clear_expired_contexts()
        logger.info("Expired memory cleared.")


@app.on_event("startup")
async def startup_event():
    asyncio.create_task(clear_expired_memory_loop())
    logger.info("Background memory cleanup task started.")
