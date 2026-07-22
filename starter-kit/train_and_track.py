"""Train a small baseline model and log reproducible evidence to MLflow."""

from __future__ import annotations

import argparse
import csv
import json
import time
from pathlib import Path

import mlflow
import mlflow.sklearn
from sklearn.datasets import load_wine
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, f1_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

from mlflow_teaching import CourseContext, configure_mlflow


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-name", default="baseline", help="Short name for this comparison.")
    parser.add_argument("--c", type=float, default=1.0, help="Inverse regularisation strength.")
    parser.add_argument("--max-iter", type=int, default=1000, help="Maximum optimiser iterations.")
    parser.add_argument("--seed", type=int, default=42, help="Train/test split seed.")
    parser.add_argument("--test-size", type=float, default=0.2, help="Held-out test fraction.")
    return parser.parse_args()


def write_artifacts(
    directory: Path,
    report: dict[str, object],
    matrix: list[list[int]],
    class_names: list[str],
) -> None:
    reports = directory / "reports"
    reports.mkdir(parents=True, exist_ok=True)
    (reports / "summary.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    if len(class_names) != len(matrix):
        raise ValueError("Confusion-matrix rows must match the supplied class names.")
    with (reports / "confusion_matrix.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["actual/predicted", *class_names])
        for class_name, row in zip(class_names, matrix):
            writer.writerow([class_name, *row])


def main() -> None:
    args = parse_args()
    context = CourseContext.from_environment()
    configure_mlflow(context)

    wine = load_wine()
    x_train, x_test, y_train, y_test = train_test_split(
        wine.data,
        wine.target,
        test_size=args.test_size,
        random_state=args.seed,
        stratify=wine.target,
    )
    pipeline = Pipeline(
        [
            ("scale", StandardScaler()),
            ("model", LogisticRegression(C=args.c, max_iter=args.max_iter, random_state=args.seed)),
        ]
    )

    started = time.perf_counter()
    with mlflow.start_run(run_name=args.run_name) as run:
        mlflow.set_tags(context.tags)
        mlflow.log_params(
            {
                "dataset": "sklearn-wine",
                "model": "logistic-regression",
                "C": args.c,
                "max_iter": args.max_iter,
                "seed": args.seed,
                "test_size": args.test_size,
            }
        )
        pipeline.fit(x_train, y_train)
        predictions = pipeline.predict(x_test)
        duration_seconds = time.perf_counter() - started

        accuracy = accuracy_score(y_test, predictions)
        macro_f1 = f1_score(y_test, predictions, average="macro")
        mlflow.log_metrics(
            {
                "accuracy": accuracy,
                "macro_f1": macro_f1,
                "train_seconds": duration_seconds,
            }
        )

        report = classification_report(y_test, predictions, target_names=wine.target_names, output_dict=True)
        matrix = confusion_matrix(y_test, predictions).tolist()
        artifact_directory = Path(".mlflow_artifacts") / run.info.run_id
        write_artifacts(artifact_directory, report, matrix, list(wine.target_names))
        mlflow.log_artifacts(str(artifact_directory / "reports"), artifact_path="reports")
        mlflow.sklearn.log_model(pipeline, name="model", input_example=x_test[:3])

        print(f"Run ID: {run.info.run_id}")
        print(f"Experiment: {context.experiment_name}")
        print(f"Tracking URI: {mlflow.get_tracking_uri()}")
        print(f"Accuracy: {accuracy:.3f} | Macro F1: {macro_f1:.3f}")
        print("Next: compare this run with a baseline in the MLflow UI, then inspect reports/.")


if __name__ == "__main__":
    main()
