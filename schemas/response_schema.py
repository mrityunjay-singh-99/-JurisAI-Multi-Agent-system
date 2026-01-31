from pydantic import BaseModel
from typing import Any, Optional


class APIResponse(BaseModel):
    """
    Standard API response wrapper.
    """
    success: bool
    message: Optional[str] = None
    data: Any = None
