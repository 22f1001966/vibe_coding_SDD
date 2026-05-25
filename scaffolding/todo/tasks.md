# TODO App Task Backlog

## Immediate scaffolding tasks

- Create server-side rendered entry page for the TODO app.
- Add board listing and board detail rendering via FastAPI + Jinja2.
- Define initial in-memory sample data for boards and tasks.
- Implement API endpoints for task listing, creation, and update.
- Expose a kanban column view endpoint for board task grouping.
- Keep the implementation Python-only with no JS/Vite build pipeline.

## Short-term features

- Add task creation and edit forms using server-rendered HTML.
- Support board filters by status, assignee, and priority.
- Add a page for board-level summary metrics.
- Add navigation from the root info page to TODO views.
- Add basic validation and user-facing error handling.

## Medium-term features

- Add drag-and-drop task movement between kanban columns.
- Support multiple board layouts or different board types.
- Add task comments, history, and audit metadata.
- Add board/team assignment and access context.
- Persist tasks in a database or lightweight storage layer.

## Long-term vision

- Build a full kanban board experience with swimlanes and card detail pages.
- Add user sessions, ownership, and role-based board access.
- Add export/import of board state and task lists.
- Add notifications and integrations for task changes.
