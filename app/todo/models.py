from __future__ import annotations

from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

TaskStatus = Literal["backlog", "todo", "in_progress", "review", "done", "blocked"]
TaskPriority = Literal["low", "medium", "high", "urgent"]


class Task(BaseModel):
    """Internal task model for the TODO app."""

    model_config = ConfigDict(frozen=True)

    id: int
    title: str
    description: str
    status: TaskStatus
    priority: TaskPriority
    board_id: int
    assignee: str | None = None
    created_at: datetime
    updated_at: datetime


class TaskCreate(BaseModel):
    title: str = Field(..., min_length=3)
    description: str = Field(..., min_length=0)
    status: TaskStatus = "backlog"
    priority: TaskPriority = "medium"
    board_id: int = 1
    assignee: str | None = None


class TaskUpdate(BaseModel):
    title: str | None = Field(None, min_length=3)
    description: str | None = Field(None, min_length=0)
    status: TaskStatus | None = None
    priority: TaskPriority | None = None
    assignee: str | None = None


class TaskPublic(BaseModel):
    id: int
    title: str
    description: str
    status: TaskStatus
    priority: TaskPriority
    board_id: int
    assignee: str | None = None
    created_at: datetime
    updated_at: datetime

    @classmethod
    def from_internal(cls, task: Task) -> "TaskPublic":
        return cls(**task.model_dump())


class TaskListResponse(BaseModel):
    items: list[TaskPublic]
    total: int
    offset: int
    limit: int


class Board(BaseModel):
    id: int
    name: str
    columns: list[TaskStatus]
    team: str
    created_at: datetime


class BoardPublic(BaseModel):
    id: int
    name: str
    columns: list[TaskStatus]
    team: str
    created_at: datetime

    @classmethod
    def from_internal(cls, board: Board) -> "BoardPublic":
        return cls(**board.model_dump())


class BoardListResponse(BaseModel):
    items: list[BoardPublic]
    total: int
