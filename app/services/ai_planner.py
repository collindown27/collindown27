from datetime import datetime, timezone

from app.models import Assignment, PlanTask


class AIPlanner:
    """Converts assignments into a practical study plan.

    In production, replace with LLM provider SDK calls.
    """

    def generate_plan(self, assignments: list[Assignment], hours_per_week: int) -> list[PlanTask]:
        tasks: list[PlanTask] = []

        for assignment in assignments:
            tasks.append(
                PlanTask(
                    task=f"Break down and start: {assignment.title}",
                    estimated_minutes=90 if hours_per_week >= 10 else 60,
                    priority="high",
                    rationale="Upcoming deadline and graded deliverable.",
                )
            )

            tasks.append(
                PlanTask(
                    task=f"Review and submit: {assignment.title}",
                    estimated_minutes=45,
                    priority="medium",
                    rationale=f"Reserve final review window before {assignment.due_at.isoformat()}.",
                )
            )

        # Basic sort heuristic; production should use due dates and workload balancing.
        tasks.sort(key=lambda t: (t.priority != "high", t.estimated_minutes))
        return tasks
