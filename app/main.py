"""FastAPI HTTP layer for the Reports and TODO apps."""

from __future__ import annotations

from datetime import datetime
from pathlib import Path

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import HTMLResponse

from app.models import ReportListResponse, ReportPublic, ReportStatus
from app.reports import query
from app.todo.api import router as todo_router

app = FastAPI(title="SDD Workshop — Reports + TODO API", version="0.1.0")
app.include_router(todo_router)

templates = Jinja2Templates(directory=str(Path(__file__).resolve().parent / "templates"))


@app.get("/", response_class=HTMLResponse)
def info_page(request: Request) -> HTMLResponse:
    return templates.TemplateResponse("info.html", {"request": request})


@app.get("/", response_class=HTMLResponse)
def landing_page() -> HTMLResponse:
    return HTMLResponse(
        """
        <!DOCTYPE html>
        <html lang='en'>
        <head>
            <meta charset='UTF-8' />
            <meta name='viewport' content='width=device-width, initial-scale=1.0' />
            <title>Spec Driven Development — Vibe Coding</title>
            <style>
                body { margin: 0; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background: #f3f6fb; color: #111827; }
                .container { max-width: 960px; margin: 0 auto; padding: 2rem; }
                .card { background: white; border-radius: 1rem; box-shadow: 0 18px 40px rgba(15, 23, 42, 0.08); padding: 2rem; }
                h1 { margin-top: 0; font-size: 2.5rem; line-height: 1.1; }
                h2 { margin-bottom: 0.5rem; color: #1e3a8a; }
                p, li { line-height: 1.75; }
                ul { padding-left: 1.35rem; }
                .badge { display: inline-flex; align-items: center; gap: 0.5rem; margin-top: 1rem; padding: 0.6rem 1rem; background: #e0f2fe; color: #0369a1; border-radius: 999px; font-weight: 700; }
                a { color: #2563eb; text-decoration: none; }
                a:hover { text-decoration: underline; }
                .example { background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 0.75rem; padding: 1rem; margin-top: 1rem; }
                .section { margin-top: 1.8rem; }
            </style>
        </head>
        <body>
            <div class='container'>
                <div class='card'>
                    <div class='badge'>Vibe Coding — Spec Driven Development</div>
                    <h1>Welcome to the Spec Driven Development demo for Om Prakash</h1>
                    <p>This landing page explains the Vibe Coding approach and how to use this Python-first FastAPI app to build features, verify requirements, and evolve the app incrementally.</p>

                    <div class='section'>
                        <h2>What is Vibe Coding?</h2>
                        <p>Vibe Coding is a practice of building software with strong momentum, clean structure, and a developer-focused rhythm. It combines:</p>
                        <ul>
                            <li><strong>Spec driven design</strong> — start from the contract and shape the API or UI around behavior.</li>
                            <li><strong>Python-first implementation</strong> — use FastAPI, Pydantic, and simple server-side rendering instead of client-side complexity.</li>
                            <li><strong>Readable scaffolding</strong> — keep code easy to extend, test, and refactor.</li>
                            <li><strong>Practical UX</strong> — build features that are immediately usable, with minimal tooling.</li>
                        </ul>
                    </div>

                    <div class='section'>
                        <h2>How to use this app</h2>
                        <p>This project exposes a small FastAPI service and a landing page that explains the current implementation. Use the following steps to run and explore the application:</p>
                        <div class='example'>
                            <code>python -m venv .venv<br>source .venv/Scripts/activate<br>pip install -e .<br>uvicorn app.main:app --reload --port 8000</code>
                        </div>
                        <ul>
                            <li><strong>Open the landing page:</strong> <a href='/'>http://localhost:8000/</a></li>
                            <li><strong>Health check:</strong> <a href='/health'>http://localhost:8000/health</a></li>
                            <li><strong>Reports API:</strong> <a href='/reports'>http://localhost:8000/reports</a></li>
                        </ul>
                        <p>Use query parameters to filter and sort the reports API. This makes the app spec-driven because the contract is explicit and discoverable.</p>
                    </div>

                    <div class='section'>
                        <h2>Key Vibe Coding principles in this app</h2>
                        <ul>
                            <li><strong>Contract-first thinking:</strong> define models and routes before implementing details.</li>
                            <li><strong>Clear separation:</strong> keep models, data, business logic, and HTTP layers distinct.</li>
                            <li><strong>Readable defaults:</strong> use strong typing and explicit request/response shapes.</li>
                            <li><strong>Incremental expansion:</strong> build one feature at a time and add to the scaffold.</li>
                            <li><strong>Server-side rendering ready:</strong> the architecture can support HTML views in a Python-only stack.</li>
                        </ul>
                    </div>

                    <div class='section'>
                        <h2>What’s included now</h2>
                        <ul>
                            <li>FastAPI service with a health endpoint.</li>
                            <li>Reports API with filtering, sorting, and pagination.</li>
                            <li>Strong Pydantic models for public and internal data.</li>
                            <li>A spec-driven structure that can be extended with TODO/kanban features.</li>
                        </ul>
                    </div>

                    <div class='section'>
                        <h2>How to extend it</h2>
                        <p>To continue building the Vibe Coding app, use these next steps:</p>
                        <ul>
                            <li>Add a TODO/kanban module under <code>app/todo</code> with models, services, and routes.</li>
                            <li>Add a server-rendered homepage or board view using templates or HTML responses.</li>
                            <li>Add more behavior to the reports API, such as new sort fields or rating metadata.</li>
                            <li>Capture feature requirements in a spec document before coding each new route.</li>
                        </ul>
                    </div>

                    <div class='section'>
                        <h2>Usage example</h2>
                        <p>To see the reports API in action, call a URL like this:</p>
                        <div class='example'>
                            <code>http://localhost:8000/reports?sort=rating_for_vibecoding&amp;descending=false&amp;limit=10</code>
                        </div>
                        <p>This demonstrates how the API contract is intentionally designed for developers to explore and extend.</p>
                    </div>
                </div>
            </div>
        </body>
        </html>
        """
    )


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def landing_page() -> HTMLResponse:
    return HTMLResponse(
        """
        <!DOCTYPE html>
        <html lang='en'>
        <head>
            <meta charset='UTF-8' />
            <meta name='viewport' content='width=device-width, initial-scale=1.0' />
            <title>Om Prakash — Vibe Coding</title>
            <style>
                body { font-family: Arial, sans-serif; margin: 0; padding: 2rem; background: #f4f7fb; color: #1f2937; }
                .page { max-width: 860px; margin: 0 auto; background: white; padding: 2rem; border-radius: 1rem; box-shadow: 0 16px 40px rgba(15, 23, 42, 0.08); }
                h1 { margin-top: 0; color: #0f172a; }
                .badge { display: inline-block; margin-top: 0.75rem; padding: 0.35rem 0.75rem; background: #e0f2fe; color: #0369a1; border-radius: 999px; font-size: 0.95rem; }
                section { margin-top: 1.5rem; }
                ul { margin: 0.75rem 0 0 1.5rem; }
                a { color: #0369a1; text-decoration: none; }
            </style>
        </head>
        <body>
            <div class='page'>
                <h1>Om Prakash — Vibe Coding Skills</h1>
                <div class='badge'>Server-side Python driven experience</div>
                <p>This new feature adds a landing page for Om Prakash, showcasing a vibe coding mindset built around clean FastAPI design and server-rendered web pages.</p>
                <section>
                    <h2>About the vibe</h2>
                    <p>Om Prakash brings a practical, Python-first approach to web development. The focus is on:</p>
                    <ul>
                        <li>Fast and maintainable API design using FastAPI.</li>
                        <li>Server-side rendering for a lightweight, no-JavaScript frontend.</li>
                        <li>Rapid feature scaffolding with clear structure and clean separation of concerns.</li>
                        <li>Kanban-style task planning and future-ready TODO app growth.</li>
                    </ul>
                </section>
                <section>
                    <h2>Why this matters</h2>
                    <p>This page is a starting point for future feature additions. It makes the app more approachable, adds a personal touch, and gives the TODO project a clear identity.</p>
                </section>
                <section>
                    <h2>Next steps</h2>
                    <ul>
                        <li>Extend this page with task creation and board overview details.</li>
                        <li>Add direct links to `/todo` and `/reports` for navigation.</li>
                        <li>Build more features around the kanban TODO backbone.</li>
                    </ul>
                </section>
            </div>
        </body>
        </html>
        """
    )


@app.get("/reports", response_model=ReportListResponse)
def list_reports(
    status: ReportStatus | None = Query(None, description="Filter by status"),
    date_from: datetime | None = Query(None, description="Lower bound on created_at (inclusive)"),
    date_to: datetime | None = Query(None, description="Upper bound on created_at (inclusive)"),
    sort: str = Query("created_at", description="Sort field"),
    descending: bool = Query(True, description="Sort descending"),
    offset: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=200),
) -> ReportListResponse:
    """Return a paginated list of reports.

    Public fields only — `internal_id` and `owner_email` are stripped via
    `ReportPublic.from_internal`.
    """

    try:
        rows = query(
            status=status,
            date_from=date_from,
            date_to=date_to,
            sort=sort,
            descending=descending,
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e)) from e

    page = rows[offset : offset + limit]
    return ReportListResponse(
        items=[ReportPublic.from_internal(r) for r in page],
        total=len(rows),
        offset=offset,
        limit=limit,
    )


