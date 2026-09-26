from __future__ import annotations

from collections.abc import Callable
from typing import Any

from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError


def service_call(operation: Callable[..., Any], *args: Any, **kwargs: Any) -> Any:
    try:
        return operation(*args, **kwargs)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except IntegrityError as exc:
        raise HTTPException(status_code=409, detail="Resource conflicts with existing data") from exc


def require_result(value: Any, detail: str = "Resource not found") -> Any:
    if value is None:
        raise HTTPException(status_code=404, detail=detail)
    return value


def require_deleted(value: bool, detail: str = "Resource not found") -> None:
    if not value:
        raise HTTPException(status_code=404, detail=detail)
