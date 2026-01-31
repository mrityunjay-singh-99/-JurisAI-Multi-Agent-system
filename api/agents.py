from fastapi import APIRouter
from app.agents.registry import agent_registry
from app.schemas.agent_schema import AgentInfo

router = APIRouter(prefix="/agents", tags=["Agents"])


@router.get("", response_model=list[AgentInfo])
def list_agents():
    return agent_registry.list_agents()
