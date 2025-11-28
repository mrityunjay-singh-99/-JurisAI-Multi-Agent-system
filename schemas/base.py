# app/schemas/base.py
from pydantic import BaseModel, Field
from datetime import datetime

class BaseSchema(BaseModel):
    """Base schema for all agent data models."""
    created_at: datetime = Field(default_factory=datetime.utcnow)
    source: str = Field(default="system")

    class Config:
        from_attributes = True
        str_strip_whitespace = True
        validate_assignment = True
