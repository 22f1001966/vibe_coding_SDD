# TODO App Design

## Architecture

The TODO app follows a modular structure:

- `app/todo/models.py` — domain models for tasks, boards, and paginated responses.
- `app/todo/data.py` — in-memory seed data for boards and tasks.
- `app/todo/services.py` — business logic for list, create, update, and kanban grouping.
- `app/todo/api.py` — FastAPI router exposing API endpoints and server-rendered views.
- `app/templates` — shared Jinja2 templates for HTML pages.

## Data model

### Task

- `id`: integer
- `title`: string
- `description`: string
- `status`: one of backlog, todo, in_progress, review, done, blocked
- `priority`: low, medium, high, urgent
- `board_id`: integer
- `assignee`: optional user name
- `created_at`, `updated_at`: timestamps

### Board

- `id`: integer
- `name`: string
- `columns`: list of column keys for the kanban board
- `team`: team or owner name
- `created_at`: timestamp

## Endpoints

### Server-rendered pages

- `GET /` — info page with app context and roadmap.
- `GET /todo` — board list rendered server-side.
- `GET /todo/board/{board_id}` — kanban board view rendered server-side.

### JSON API

- `GET /todo/boards` — list boards.
- `GET /todo/boards/{board_id}` — board metadata.
- `GET /todo/boards/{board_id}/tasks` — tasks for a specific board.
- `GET /todo/tasks` — filtered task list.
- `POST /todo/tasks` — create a task.
- `PATCH /todo/tasks/{task_id}` — update a task.
- `GET /todo/kanban/{board_id}` — grouped tasks by column.

## Rendering strategy

- Use `Jinja2Templates` with FastAPI for HTML rendering.
- Keep markup simple and self-contained.
- Avoid client-side JS for the first iteration.
- Use the root info page as a landing page and future extension point.

## Future design notes

### Persistence

- Replace `app/todo/data.py` with a repository layer backed by SQLite or SQLAlchemy.
- Keep the service layer abstracted from storage implementation.

### UI enhancements

- Add forms for task creation and update directly in templates.
- Add board filters and a summary dashboard.
- Add server-side pagination for task lists.

### Feature expansion

- Add board-specific swimlanes and drag-and-drop support.
- Add task comments, attachments, and audit history.
- Add user/session support and team-based board access.
