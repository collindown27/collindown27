# Study Planner Web App (Canvas → AI Plan)

This project is a starter architecture for a student-focused web app that:

1. Pulls assignments from Canvas.
2. Sends assignment details to an AI planning service.
3. Returns a comprehensive, prioritized execution plan.

## Suggested stack

- **Backend:** Python + FastAPI
- **Frontend:** React (or Next.js)
- **DB:** PostgreSQL
- **Queue/Jobs:** Celery + Redis (optional for async sync and planning jobs)
- **Auth:** Canvas OAuth2 + app session/JWT

## High-level architecture

- `app/main.py` — API entrypoint and routes.
- `app/models.py` — request/response and domain models.
- `app/services/canvas_client.py` — Canvas API integration (token-based).
- `app/services/ai_planner.py` — AI prompt orchestration for study-plan generation.

### Key flow

1. Student authenticates with Canvas.
2. `/assignments/sync` fetches assignments from Canvas API.
3. `/plans/generate` builds a study plan from assignment payloads.
4. Frontend displays plan grouped by due date, urgency, and estimated time.

## Run locally

### 1) Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2) Install dependencies

```bash
pip install -r requirements.txt
```

### 3) Start the API

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 4) Test endpoints

Health:

```bash
curl http://127.0.0.1:8000/health
```

Sync assignments (uses stub data for now):

```bash
curl -X POST 'http://127.0.0.1:8000/assignments/sync?student_id=student_123'   -H 'canvas-access-token: demo-token'
```

Generate a plan:

```bash
curl -X POST 'http://127.0.0.1:8000/plans/generate'   -H 'content-type: application/json'   -d '{
    "student_id": "student_123",
    "hours_per_week": 10,
    "assignments": [
      {
        "id": "asg_1",
        "course_name": "Biology 101",
        "title": "Cell Division Worksheet",
        "due_at": "2026-03-01T23:59:00Z",
        "points_possible": 20,
        "description": "Complete questions 1-10 and submit PDF."
      }
    ]
  }'
```

Open interactive API docs at `http://127.0.0.1:8000/docs`.

## Canvas API endpoints to use (examples)

- `GET /api/v1/courses`
- `GET /api/v1/courses/:course_id/assignments`

## Security notes

- Store Canvas tokens encrypted at rest.
- Never log full OAuth tokens.
- Add per-user data partitioning in DB queries.
- Add rate limiting and retry/backoff for external APIs.

## Next implementation milestones

1. Add real Canvas OAuth flow and token refresh.
2. Persist assignments and plans in PostgreSQL.
3. Add calendar-aware scheduling (avoid class times).
4. Add “plan regeneration” when new assignments arrive.
5. Add tests for planner quality and deadline handling.
