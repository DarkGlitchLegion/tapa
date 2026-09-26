from __future__ import annotations

from datetime import time

from pydantic import BaseModel, ConfigDict, Field, model_validator

from app.schemas.schema_enums import ShiftStatus


class ShiftBase(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str = Field(min_length=1, max_length=255)
    start_time: time
    end_time: time
    status: ShiftStatus = ShiftStatus.active

    @model_validator(mode="after")
    def validate_time_order(self) -> ShiftBase:
        if self.start_time >= self.end_time:
            raise ValueError("start_time must be earlier than end_time")
        return self
