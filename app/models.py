from datetime import datetime
from pydantic import BaseModel, Field
from typing import List


class Assignment(BaseModel):
    id: str
    course_name: str
    title: str
    due_at: datetime
    points_possible: float | None = None
    description: str | None = None


class PlanTask(BaseModel):
    task: str
    estimated_minutes: int = Field(..., ge=5)
    priority: str
    rationale: str


class PlanRequest(BaseModel):
    student_id: str
    assignments: List[Assignment]
    hours_per_week: int = Field(..., ge=1, le=80)


class PlanResponse(BaseModel):
    student_id: str
    generated_at: datetime
    tasks: List[PlanTask]
