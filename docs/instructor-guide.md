# Instructor guide: adopt the kit for a course

This kit is meant to make MLflow a small, repeatable part of assessment—not a new infrastructure project for every course.

## Before the term

### 1. Publish a course configuration contract

Give learners the tracking URI through an approved environment mechanism and publish values for the remaining variables.

| Setting | Course team decides | Example |
| --- | --- | --- |
| Tracking URI | institution-hosted MLflow endpoint | `https://mlflow.example.edu` |
| Course ID | stable short namespace | `ds101` |
| Term | teaching period | `2026-s1` |
| Assignment ID | assessment/lab label | `a1` |
| Learner ID | opaque individual/team identifier | `team-042` |

The helper generates the experiment name `course_id/term/assignment_id`; it uses the other values as searchable tags. This is intentionally enough structure for filters and marking while avoiding PII.

### 2. Run the kit in the same environment learners will use

```bash
cd starter-kit
python -m pip install -r requirements.txt
python smoke_test.py
python train_and_track.py --run-name baseline
```

Check that a course account can see the run, artifact links work, and the UI permits comparison. Do this again before the first deadline after any platform change.

### 3. State an explicit assessment rule

Tell students whether MLflow evidence is formative, required for a milestone, or part of the assessment rubric. A practical rubric evaluates:

| Criterion | Evidence |
| --- | --- |
| Experimental design | a meaningful baseline and controlled comparison |
| Reproducibility | parameters, code reference, run ID, and required artifact |
| Evaluation | relevant metric and limitation clearly stated |
| Communication | concise recommendation tied to evidence |

## During delivery

1. Demonstrate the [student quickstart](student-quickstart.md) in the first lab.
2. Give students one low-stakes smoke-test submission before an assessed deadline.
3. Ask for run IDs, not UI screenshots, for evidence.
4. Have TAs use the [triage guide](ta-triage.md) so recurring issues turn into a FAQ rather than many one-off fixes.

## Review a submission efficiently

Filter the course experiment by `course_id`, `term`, `assignment_id`, and `learner_id`, then open the supplied run ID. Review the configuration, final metrics, and required artifact before reading the learner’s interpretation. If a run is missing, use the stated outage policy rather than making an ad-hoc exception.

## Platform hand-off and retention

For a shared service, use course-scoped permissions where supported, publish an artifact-size limit, monitor deadline windows, and agree term-end archival and retention with the platform owner. MLflow’s official [Tracking Server](https://mlflow.org/docs/latest/self-hosting/architecture/tracking-server/) and [artifact-store](https://mlflow.org/docs/latest/self-hosting/architecture/artifact-store/) documentation should drive the institution-specific setup.

