# Starter kit

The two commands below are deliberately the only commands a student needs to learn first:

```bash
python smoke_test.py
python train_and_track.py --run-name baseline
```

`mlflow_teaching.py` holds the teaching configuration contract. In a real assignment, copy its small `CourseContext` and `configure_mlflow` pattern into the project instead of hard-coding a server URL, identifier, or credential.

The training example is intentionally simple so students can focus on experimental evidence. It logs a scikit-learn pipeline, parameters, metrics, a JSON summary, and a confusion-matrix CSV. The provided dataset is bundled with scikit-learn and is suitable only for practice—not for making a real-world decision.

