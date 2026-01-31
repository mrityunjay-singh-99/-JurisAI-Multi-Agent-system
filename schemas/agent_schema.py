from pydantic import BaseModel


class AgentInfo(BaseModel):
    """
    Schema representing an agent.
    """
    name: str
    role: str
