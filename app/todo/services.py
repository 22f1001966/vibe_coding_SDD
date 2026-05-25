from __future__ import annotations

from datetime import datetime, timezone
from typing import Iterable

from app.todo.data import all_boards, all_tasks, append_task, get_board, get_task, next_task_id, replace_task, tasks_for_board
from app.todo.models import (
    Board,
    Task,
    TaskCreate,
    TaskListResponse,
    TaskPriority,
    TaskPublic,
    TaskStatus,
    TaskUpdate,
    BoardListResponse,
)

_SORTABLE_FIELDS = {"id", "title", "status", "priority", "created_at", "updated_at"}


def list_tasks(
    *,
    board_id: int | None = None,
    status: TaskStatus | None = None,
    assignee: str | None = None,
    sort: str = "updated_at",
    descending: bool = True,
) -> list[Task]:
    if sort not in _SORTABLE_FIELDS:
        raise ValueError(f"Unsupported sort field: {sort!r}")

    rows: Iterable[Task] = all_tasks()

    if board_id is not None:
        rows = (task for task in rows if task.board_id == board_id)
    if status is not None:
        rows = (task for task in rows if task.status == status)
    if assignee is not None:
        rows = (task for task in rows if task.assignee and task.assignee.lower() == assignee.lower())

    return sorted(rows, key=lambda task: getattr(task, sort), reverse=descending)


def list_boards() -> list[Board]:
    return all_boards()


def get_board_with_tasks(board_id: int) -> Board | None:
    return get_board(board_id)


def create_task(payload: TaskCreate) -> Task:
    board = get_board(payload.board_id)
    if board is None:
        raise ValueError(f"Unknown board_id: {payload.board_id}")

    now = datetime.now(timezone.utc)
    task = Task(
        id=next_task_id(),
        title=payload.title,
        description=payload.description,
        status=payload.status,
        priority=payload.priority,
        board_id=payload.board_id,
        assignee=payload.assignee,
        created_at=now,
        updated_at=now,
    )
    append_task(task)
    return task


def update_task(task_id: int, payload: TaskUpdate) -> Task:
    task = get_task(task_id)
    if task is None:
        raise ValueError(f"Task {task_id} not found")

    updated = task.model_copy(update={
        k: v for k, v in payload.model_dump(exclude_none=True).items()
    })
    updated = updated.model_copy(update={"updated_at": datetime.now(timezone.utc)})

    return replace_task(task_id, updated)


def kanban_columns(board_id: int) -> dict[str, list[Task]]:
    board = get_board(board_id)
    if board is None:
        raise ValueError(f"Board {board_id} not found")

    tasks = tasks_for_board(board_id)
    return {column: [task for task in tasks if task.status == column] for column in board.columns}
