from __future__ import annotations
from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field

class RoleBase(BaseModel):
    model_config = ConfigDict(extra="forbid")
    
    role_name: str = Field(min_length=1, max_length=255)
    description: str = Field(min_length=1, max_length=255)



