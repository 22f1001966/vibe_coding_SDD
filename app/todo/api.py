from __future__ import annotations

from pathlib import Path as PathLib

from fastapi import APIRouter, HTTPException, Path, Query, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from app.todo.models import (
    BoardListResponse,
    BoardPublic,
    TaskCreate,
    TaskListResponse,
    TaskPublic,
    TaskUpdate,
)
from app.todo.services import (
    create_task,
    get_board_with_tasks,
    kanban_columns,
    list_boards,
    list_tasks,
    update_task,
)

router = APIRouter(prefix="/todo", tags=["todo"])

templates = Jinja2Templates(directory=str(PathLib(__file__).resolve().parent / "templates"))


@router.get("/", response_class=HTMLResponse)
def todo_index(request: Request) -> HTMLResponse:
    boards = list_boards()
    return templates.TemplateResponse(
        "todo/index.html",
        {"request": request, "boards": boards},
    )


@router.get("/board/{board_id}", response_class=HTMLResponse)
def todo_board(request: Request, board_id: int = Path(..., ge=1)) -> HTMLResponse:
    board = get_board_with_tasks(board_id)
    if board is None:
        raise HTTPException(status_code=404, detail="Board not found")

    columns = kanban_columns(board_id)
    return templates.TemplateResponse(
        "todo/board.html",
        {"request": request, "board": board, "columns": columns},
    )


@router.get("/boards", response_model=BoardListResponse)
def get_boards() -> BoardListResponse:
    boards = list_boards()
    return BoardListResponse(
        items=[BoardPublic.from_internal(board) for board in boards],
        total=len(boards),
    )


@router.get("/boards/{board_id}", response_model=BoardPublic)
def get_board(board_id: int = Path(..., ge=1)) -> BoardPublic:
    board = get_board_with_tasks(board_id)
    if board is None:
        raise HTTPException(status_code=404, detail="Board not found")
    return BoardPublic.from_internal(board)


@router.get("/boards/{board_id}/tasks", response_model=TaskListResponse)
def get_board_tasks(
    board_id: int = Path(..., ge=1),
    sort: str = Query("updated_at", description="Sort field"),
    descending: bool = Query(True, description="Sort descending"),
    offset: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=200),
):
    try:
        rows = list_tasks(board_id=board_id, sort=sort, descending=descending)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    page = rows[offset : offset + limit]
    return TaskListResponse(
        items=[TaskPublic.from_internal(task) for task in page],
        total=len(rows),
        offset=offset,
        limit=limit,
    )


@router.get("/tasks", response_model=TaskListResponse)
def get_tasks(
    board_id: int | None = Query(None, ge=1),
    status: str | None = Query(None),
    assignee: str | None = Query(None),
    sort: str = Query("updated_at", description="Sort field"),
    descending: bool = Query(True, description="Sort descending"),
    offset: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=200),
):
    try:
        rows = list_tasks(board_id=board_id, status=status, assignee=assignee, sort=sort, descending=descending)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    page = rows[offset : offset + limit]
    return TaskListResponse(
        items=[TaskPublic.from_internal(task) for task in page],
        total=len(rows),
        offset=offset,
        limit=limit,
    )


@router.post("/tasks", response_model=TaskPublic, status_code=201)
def post_task(payload: TaskCreate) -> TaskPublic:
    try:
        task = create_task(payload)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return TaskPublic.from_internal(task)


@router.patch("/tasks/{task_id}", response_model=TaskPublic)
def patch_task(task_id: int = Path(..., ge=1), payload: TaskUpdate = ...):
    try:
        task = update_task(task_id, payload)
    except ValueError as exc:
        raise HTTPException(status_code=404 if "not found" in str(exc).lower() else 400, detail=str(exc)) from exc
    return TaskPublic.from_internal(task)


@router.get("/kanban/{board_id}")
def get_kanban(board_id: int = Path(..., ge=1)) -> dict[str, list[TaskPublic]]:
    try:
        columns = kanban_columns(board_id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    return {
        column: [TaskPublic.from_internal(task) for task in tasks]
        for column, tasks in columns.items()
    }
