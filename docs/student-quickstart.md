# Student quickstart: your first tracked experiment

**Time:** 25–30 minutes  
**You will learn:** how to connect to MLflow, create a run, inspect the evidence, and make a defensible comparison.

MLflow is not a second place to train your model. Keep using the notebook, IDE, or compute environment you already use. MLflow records the evidence from each experimental run so that you and your marker can later inspect it.

## 1. Set up the learning environment

Clone or download this repository, then install the starter-kit requirements.

```bash
cd starter-kit
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Your course site may provide a `MLFLOW_TRACKING_URI`. Set it only in your shell, notebook secret store, or managed environment—not in code committed to Git.

```bash
export MLFLOW_TRACKING_URI="https://mlflow.example.edu"
export COURSE_ID="ds101"
export COURSE_TERM="2026-s1"
export ASSIGNMENT_ID="a1"
export LEARNER_ID="student-opaque-123"
```

`LEARNER_ID` can be an individual’s opaque identifier or a course-issued team ID. Do not use names, emails, or student numbers in run names or tags.

## 2. Prove that the connection works

Run the smoke test before beginning an assessed task.

```bash
python smoke_test.py
```

It creates one tiny run and prints its run ID. If you are learning locally, it uses the local `starter-kit/mlflow.db` database; if you use the course service, it should appear in the course MLflow UI.

## 3. Log a baseline

```bash
python train_and_track.py --run-name baseline
```

The example trains a logistic-regression classifier on the built-in Wine dataset and records:

- the train/test split and hyperparameters;
- accuracy, macro F1, and training duration;
- a small JSON report and confusion matrix; and
- the trained model.

At the end, copy the displayed run ID into your notes. A **run** is one execution of a piece of data-science code; an **experiment** groups related runs.

## 4. Make one deliberate comparison

Change one variable and give the run a meaningful name.

```bash
python train_and_track.py --run-name lower-regularisation --c 0.2
```

Open the MLflow experiment in the UI. For local practice, start it in a second terminal with `mlflow ui --backend-store-uri sqlite:///mlflow.db`, then visit `http://127.0.0.1:5000`. Select the two runs and compare their parameters, metrics, and artifacts.

Before you choose a winner, answer:

1. What changed?
2. Which metric is relevant to the task, and why?
3. Did the run finish successfully?
4. Is there enough evidence to reproduce the result?

## 5. Write down your evidence

For each assessment, follow the [evidence and submission guide](evidence-and-submission.md). Normally your evidence is a run ID plus a short interpretation—not a screenshot alone.

## If something goes wrong

| Symptom | First check |
| --- | --- |
| `ModuleNotFoundError` | Activate `.venv`, then run `python -m pip install -r requirements.txt`. |
| Run is only on your machine | Confirm `MLFLOW_TRACKING_URI` was set before Python started. |
| `401`/`403` or sign-in loop | Use the course’s approved browser/SSO route; do not share credentials with teammates. |
| Upload error | Reduce artifacts to the required report/model; do not upload raw course data. |
| You cannot access the service near a deadline | Follow the course outage fallback and keep your local run output, command, and timestamp. |

For API details and examples beyond this kit, use the official [MLflow Tracking quickstart](https://mlflow.org/docs/latest/ml/tracking/) and [Tracking APIs](https://mlflow.org/docs/latest/ml/tracking/tracking-api/).
