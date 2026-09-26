from __future__ import annotations

from datetime import time

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.schema_enums import ShiftStatus


class ShiftBase(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str = Field(min_length=1, max_length=255)
    start_time: time
    end_time: time
    status: ShiftStatus = ShiftStatus.active

    @property
    def is_overnight(self) -> bool:
        return self.end_time <= self.start_time
