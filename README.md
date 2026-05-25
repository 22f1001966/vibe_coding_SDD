# Reports API

A small FastAPI service that exposes a paginated `/reports` endpoint backed by a deterministic in-memory dataset.

## Layout

```
app/
├── __init__.py
├── data.py        # Seed dataset (120 rows, deterministic)
├── models.py      # Pydantic models — internal vs public
├── reports.py     # Filter / sort / pagination query layer
└── main.py        # FastAPI HTTP layer
```

## Requirements

- Python 3.10+
- pip

## Setup

```bash
git clone https://github.com/IITMBSMLOps/SpecDrivenDevelopmentBase.git
cd SpecDrivenDevelopmentBase

python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate

pip install -e .
```

## Run the API

```bash
uvicorn app.main:app --reload --port 8000
```

Then hit it from another terminal:

```bash
curl "http://localhost:8000/health"
curl "http://localhost:8000/reports?limit=3" | python -m json.tool
```

## Endpoints

| Method | Path       | Description                                            |
| ------ | ---------- | ------------------------------------------------------ |
| GET    | `/health`  | Liveness probe — returns `{"status": "ok"}`.           |
| GET    | `/reports` | Paginated list of reports with filtering and sorting.  |
| GET    | `/todo/boards` | List available kanban boards.                        |
| GET    | `/todo/boards/{board_id}` | Get a board definition.                  |
| GET    | `/todo/boards/{board_id}/tasks` | List tasks for a board.              |
| GET    | `/todo/tasks` | List tasks across boards with filters.               |
| POST   | `/todo/tasks` | Create a new task.                                   |
| PATCH  | `/todo/tasks/{task_id}` | Update a task.                              |
| GET    | `/todo/kanban/{board_id}` | Return tasks grouped by kanban column.         |
| GET    | `/` | Static info page with app and roadmap details. |

## TODO App Scaffolding

The new TODO app is scaffolded under `app/todo` with a kanban-first design:

- `app/todo/models.py` — domain models for tasks, boards, and paginated responses.
- `app/todo/data.py` — lightweight in-memory seed data for boards and tasks.
- `app/todo/services.py` — business logic for listing, creating, and updating tasks.
- `app/todo/api.py` — FastAPI router exposing task and board HTTP endpoints.

The scaffold is designed to evolve into a full kanban board experience, with board columns, task status transitions, and a dedicated `/todo/kanban/{board_id}` endpoint for column-grouped views.

### Server-side rendering

The TODO app also includes Python-rendered HTML pages using FastAPI + Jinja2. No JavaScript build pipeline, no Vite, and no client-side framework is required.

- `GET /` — app info and roadmap page.
- `GET /todo` — list kanban boards.
- `GET /todo/board/{board_id}` — render a board view with tasks grouped by column.

### TODO app usage

Call the same server started by `uvicorn app.main:app --reload --port 8000`.

- `GET /`
- `GET /todo`
- `GET /todo/board/1`
- `GET /todo/boards`
- `GET /todo/boards/1/tasks`
- `GET /todo/tasks`
- `POST /todo/tasks`
- `PATCH /todo/tasks/{id}`
- `GET /todo/kanban/1`

### `GET /reports` query parameters

| Param        | Type            | Default      | Notes                                            |
| ------------ | --------------- | ------------ | ------------------------------------------------ |
| `status`     | enum            | —            | One of `pending`, `approved`, `rejected`, `archived`. |
| `date_from`  | datetime (ISO)  | —            | Lower bound on `created_at` (inclusive).         |
| `date_to`    | datetime (ISO)  | —            | Upper bound on `created_at` (inclusive).         |
| `sort`       | string          | `created_at` | One of `id`, `title`, `status`, `owner`, `amount`, `rating_for_vibecoding`, `created_at`. |
| `descending` | bool            | `true`       | Sort direction.                                  |
| `offset`     | int (>=0)       | `0`          | Pagination offset.                               |
| `limit`      | int (1..200)    | `20`         | Page size.                                       |

