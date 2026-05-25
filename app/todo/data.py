from __future__ import annotations

from datetime import datetime, timedelta, timezone

from app.todo.models import Board, Task

_BOARD_COLUMNS = ["backlog", "todo", "in_progress", "review", "done", "blocked"]

_BOARDS: list[Board] = [
    Board(
        id=1,
        name="Personal",
        columns=["backlog", "todo", "in_progress", "review", "done"],
        team="Self",
        created_at=datetime(2026, 1, 12, tzinfo=timezone.utc),
    ),
    Board(
        id=2,
        name="Product",
        columns=["backlog", "todo", "in_progress", "review", "done", "blocked"],
        team="Product",
        created_at=datetime(2026, 2, 5, tzinfo=timezone.utc),
    ),
]

_TASKS: list[Task] = [
    Task(
        id=1,
        title="Define MVP task list",
        description="Capture the first set of features for the kanban workflow.",
        status="todo",
        priority="high",
        board_id=2,
        assignee="Mira",
        created_at=datetime(2026, 5, 1, tzinfo=timezone.utc),
        updated_at=datetime(2026, 5, 1, tzinfo=timezone.utc),
    ),
    Task(
        id=2,
        title="Create onboarding checklist",
        description="Add first-day steps for the new TODO board users.",
        status="backlog",
        priority="medium",
        board_id=1,
        assignee="",
        created_at=datetime(2026, 5, 3, tzinfo=timezone.utc),
        updated_at=datetime(2026, 5, 3, tzinfo=timezone.utc),
    ),
    Task(
        id=3,
        title="Review feature stories",
        description="Move the highest priority items into 'In progress'.",
        status="in_progress",
        priority="urgent",
        board_id=2,
        assignee="Dev",
        created_at=datetime(2026, 5, 4, tzinfo=timezone.utc),
        updated_at=datetime(2026, 5, 4, tzinfo=timezone.utc),
    ),
    Task(
        id=4,
        title="Document kanban column rules",
        description="Write guidance for when tickets should transit columns.",
        status="review",
        priority="medium",
        board_id=2,
        assignee="Nina",
        created_at=datetime(2026, 5, 5, tzinfo=timezone.utc),
        updated_at=datetime(2026, 5, 7, tzinfo=timezone.utc),
    ),
    Task(
        id=5,
        title="Complete UI wireframe",
        description="Draft the kanban board layout for desktop and mobile.",
        status="done",
        priority="high",
        board_id=2,
        assignee="Ravi",
        created_at=datetime(2026, 5, 2, tzinfo=timezone.utc),
        updated_at=datetime(2026, 5, 6, tzinfo=timezone.utc),
    ),
    Task(
        id=6,
        title="Fix deployment checklist",
        description="Add a task that describes production rollout steps.",
        status="blocked",
        priority="high",
        board_id=2,
        assignee="Priya",
        created_at=datetime(2026, 5, 6, tzinfo=timezone.utc),
        updated_at=datetime(2026, 5, 8, tzinfo=timezone.utc),
    ),
]


def all_tasks() -> list[Task]:
    return list(_TASKS)


def all_boards() -> list[Board]:
    return list(_BOARDS)


def get_task(task_id: int) -> Task | None:
    return next((task for task in _TASKS if task.id == task_id), None)


def get_board(board_id: int) -> Board | None:
    return next((board for board in _BOARDS if board.id == board_id), None)


def tasks_for_board(board_id: int) -> list[Task]:
    return [task for task in _TASKS if task.board_id == board_id]


def next_task_id() -> int:
    return max((task.id for task in _TASKS), default=0) + 1


def append_task(task: Task) -> None:
    _TASKS.append(task)


def replace_task(task_id: int, task: Task) -> Task:
    index = next(i for i, candidate in enumerate(_TASKS) if candidate.id == task_id)
    _TASKS[index] = task
    return task
