# MLflow Teaching Kit

A practical, student-ready introduction to MLflow experiment tracking. It is designed for a course team running several concurrent undergraduate or postgraduate data-science courses, while keeping the learner workflow short and assessable.

## Start here

| If you are… | Use this first |
| --- | --- |
| A student | [Student quickstart](docs/student-quickstart.md) → [90-minute workshop](docs/workshop.md) |
| Working in a team | [Team workflow](docs/team-workflow.md) |
| Submitting an assignment | [Evidence and submission](docs/evidence-and-submission.md) |
| Teaching or supporting a course | [Instructor guide](docs/instructor-guide.md) → [TA triage guide](docs/ta-triage.md) |

The central habit is simple: **every claimed result should be traceable to a run with its parameters, metrics, and supporting artifacts.**

## What is included

- `starter-kit/` — a runnable, dependency-light scikit-learn example that logs a baseline model to MLflow.
- `docs/` — a short learning path, workshop, team guidance, submission expectations, and support materials.
- `outputs/` — the accompanying interview presentation, updated to show the actual student learning kit.

## Try the starter kit locally

The kit works in two modes:

1. **Local practice:** leave `MLFLOW_TRACKING_URI` unset. Runs are stored in the local `starter-kit/mlflow.db` database and its adjacent MLflow artifact location.
2. **Course service:** set `MLFLOW_TRACKING_URI` to the institution-supplied tracking-server URL. Do not put passwords, tokens, names, or student IDs in the repository.

```bash
cd starter-kit
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt

# Optional: supplied by the course team for the shared service
export MLFLOW_TRACKING_URI="https://mlflow.example.edu"
export COURSE_ID="ds101"
export COURSE_TERM="2026-s1"
export ASSIGNMENT_ID="a1"
export LEARNER_ID="student-opaque-123"

python smoke_test.py
python train_and_track.py --run-name baseline
```

For local practice, launch the UI in a second terminal with `mlflow ui --backend-store-uri sqlite:///mlflow.db`, then open `http://127.0.0.1:5000`. Compare the two runs from the workshop and record the selected run ID in your assignment evidence.

## Teaching contract

The starter code deliberately uses only a small configuration contract:

| Variable | Purpose | Example |
| --- | --- | --- |
| `MLFLOW_TRACKING_URI` | Course-supplied tracking location; optional for local practice | `https://mlflow.example.edu` |
| `COURSE_ID` | Short course namespace | `ds101` |
| `COURSE_TERM` | Teaching period | `2026-s1` |
| `ASSIGNMENT_ID` | Assessment or lab identifier | `a1` |
| `LEARNER_ID` | Opaque individual or team identifier | `team-042` |

The helper converts these values into one experiment name and standard tags. It never needs a hard-coded credential or a personally identifying tag, and the example disables recording process environment variables in logged models unless the course/platform explicitly overrides that setting.

## Presentation

- [Updated interview deck](outputs/supporting-mlflow-for-teaching-learning-kit.pptx) — five-slide, 10-minute presentation with speaker notes; includes the quickstart, workshop, starter project, and support materials described above.

## Why this kit uses MLflow Tracking

MLflow Tracking records parameters, metrics, code versions, and output files for a run, then lets learners compare the resulting evidence. The official MLflow documentation is the source of truth for [Tracking](https://mlflow.org/docs/latest/ml/tracking/), [logging APIs](https://mlflow.org/docs/latest/ml/tracking/tracking-api/), and [Tracking Server](https://mlflow.org/docs/latest/self-hosting/architecture/tracking-server/) setup.

## License and local adaptation

Adapt the material to your programme's assessment policy, data-governance rules, authentication setup, artifact limits, and retention policy. The examples use only an included public scikit-learn dataset; replace them with course data only after checking the applicable privacy and sharing rules.
