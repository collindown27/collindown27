from datetime import datetime, timezone

from fastapi import FastAPI, Header, HTTPException

from app.models import Assignment, PlanRequest, PlanResponse
from app.services.ai_planner import AIPlanner
from app.services.canvas_client import CanvasClient

app = FastAPI(title="Canvas AI Study Planner")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/assignments/sync", response_model=list[Assignment])
def sync_assignments(
    student_id: str,
    canvas_access_token: str | None = Header(default=None),
) -> list[Assignment]:
    if not canvas_access_token:
        raise HTTPException(status_code=401, detail="Missing Canvas access token")

    client = CanvasClient(access_token=canvas_access_token)
    return client.fetch_assignments(student_id=student_id)


@app.post("/plans/generate", response_model=PlanResponse)
def generate_plan(payload: PlanRequest) -> PlanResponse:
    planner = AIPlanner()
    tasks = planner.generate_plan(payload.assignments, payload.hours_per_week)

    return PlanResponse(
        student_id=payload.student_id,
        generated_at=datetime.now(timezone.utc),
        tasks=tasks,
    )
