"""Small, course-safe MLflow configuration helpers."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

import mlflow


@dataclass(frozen=True)
class CourseContext:
    """The minimum metadata needed to organise teaching runs without PII."""

    course_id: str
    term: str
    assignment_id: str
    learner_id: str

    @classmethod
    def from_environment(cls) -> "CourseContext":
        return cls(
            course_id=os.getenv("COURSE_ID", "mlflow-practice"),
            # COURSE_TERM avoids colliding with the terminal's built-in TERM variable.
            term=os.getenv("COURSE_TERM", "local"),
            assignment_id=os.getenv("ASSIGNMENT_ID", "workshop"),
            learner_id=os.getenv("LEARNER_ID", "local-learner"),
        )

    @property
    def experiment_name(self) -> str:
        return f"{self.course_id}/{self.term}/{self.assignment_id}"

    @property
    def tags(self) -> dict[str, str]:
        return {
            "course_id": self.course_id,
            "term": self.term,
            "assignment_id": self.assignment_id,
            "learner_id": self.learner_id,
            "teaching_kit": "supporting-mlflow-for-teaching",
        }


def configure_mlflow(context: CourseContext) -> None:
    """Set a course server URI or a predictable local practice location."""

    # The example does not need process environment variables for inference.
    # Leave an explicit course/platform override possible, but do not record them by default.
    os.environ.setdefault("MLFLOW_RECORD_ENV_VARS_IN_MODEL_LOGGING", "false")

    tracking_uri = os.getenv("MLFLOW_TRACKING_URI")
    if tracking_uri:
        mlflow.set_tracking_uri(tracking_uri)
    else:
        # Current MLflow releases use a database-backed store for local practice.
        local_database = Path(__file__).resolve().parent / "mlflow.db"
        mlflow.set_tracking_uri(f"sqlite:///{local_database}")

    mlflow.set_experiment(context.experiment_name)
