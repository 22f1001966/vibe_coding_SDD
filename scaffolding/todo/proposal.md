# TODO App Proposal

## Purpose

Build a Python-first TODO/kanban scaffolding layer inside the existing FastAPI repository. The goal is to provide a lightweight server-rendered TODO experience that can grow into a full kanban board without introducing JavaScript build tooling.

## Objectives

- Keep the stack aligned with Python and FastAPI.
- Provide both API and server-side rendered views.
- Create a clean architecture that separates models, data, services, and HTTP routes.
- Provide a simple landing page for future feature expansion.

## Scope

Included in this proposal:

- `app/todo` package with models, services, data, and API routing.
- Jinja2-based HTML pages for informational and kanban board user flows.
- A root info page describing the app and its planned direction.
- JSON endpoints for reports, boards, tasks, and kanban column views.

Out of scope for initial scaffolding:

- Full database persistence.
- User authentication / authorization.
- Complex frontend frameworks or client-side state management.

## Success criteria

- A running FastAPI app with `GET /` and `GET /todo` pages.
- No JavaScript build pipeline or Vite dependency required for rendering.
- Clear documentation and a task backlog for further TODO feature work.
