from app.models import Assignment


class CanvasClient:
    """Thin wrapper around Canvas API calls.

    Replace stubs with real HTTP calls using an access token.
    """

    def __init__(self, access_token: str) -> None:
        self.access_token = access_token

    def fetch_assignments(self, student_id: str) -> list[Assignment]:
        # TODO: Call Canvas endpoints and normalize payload.
        # Placeholder sample data for initial integration testing.
        return [
            Assignment(
                id="asg_1",
                course_name="Biology 101",
                title="Cell Division Worksheet",
                due_at="2026-03-01T23:59:00Z",
                points_possible=20,
                description="Complete questions 1-10 and submit PDF.",
            )
        ]
