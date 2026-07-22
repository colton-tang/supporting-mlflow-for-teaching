"""Create a tiny run to verify a student's MLflow connection before a deadline."""

from __future__ import annotations

import mlflow

from mlflow_teaching import CourseContext, configure_mlflow


def main() -> None:
    context = CourseContext.from_environment()
    configure_mlflow(context)

    with mlflow.start_run(run_name="smoke-test") as run:
        mlflow.set_tags(context.tags)
        mlflow.log_param("purpose", "connectivity-check")
        mlflow.log_metric("smoke_test", 1.0)
        print(f"Smoke test succeeded. Run ID: {run.info.run_id}")
        print(f"Experiment: {context.experiment_name}")
        print(f"Tracking URI: {mlflow.get_tracking_uri()}")


if __name__ == "__main__":
    main()

