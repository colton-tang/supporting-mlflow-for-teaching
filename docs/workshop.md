# Workshop: compare experiments, then explain a choice

**Time:** 60–90 minutes  
**Format:** individual or pairs  
**Prerequisite:** complete the [student quickstart](student-quickstart.md).

## Learning outcomes

By the end of this workshop, you should be able to:

1. turn a modelling decision into a named, tracked run;
2. compare runs using both configuration and evaluation evidence;
3. inspect an artifact rather than relying only on a final score; and
4. communicate a reproducible recommendation.

## Part A — establish a baseline (15 minutes)

1. Run the baseline and open it in MLflow.

   ```bash
   cd starter-kit
   python train_and_track.py --run-name baseline
   ```

2. In your notebook or lab record, write:
   - the run ID;
   - the value of `C` and `max_iter`;
   - the accuracy and macro F1; and
   - one observation from `reports/summary.json` or the confusion matrix.

3. Explain why a run name such as `baseline` is more useful than `run-1`.

**Checkpoint:** you can point another person to the run and they can see what was trained and how it performed.

## Part B — test a hypothesis (20 minutes)

Choose one hypothesis. Keep the split seed fixed so that you are comparing the modelling choice, not a different random split.

| Hypothesis | Command |
| --- | --- |
| Stronger regularisation will simplify the model | `python train_and_track.py --run-name c-0-2 --c 0.2` |
| Weaker regularisation may improve fit | `python train_and_track.py --run-name c-5 --c 5` |
| Optimiser budget may affect convergence | `python train_and_track.py --run-name max-iter-200 --max-iter 200` |

In MLflow, compare the new run with the baseline. Record the one variable you changed and any metric change. If the result is surprising, that is a finding—not a failure.

## Part C — inspect the evidence (20 minutes)

Open the artifacts for both runs.

1. Read `reports/summary.json`. Which class has the lowest recall?
2. Open `reports/confusion_matrix.csv`. Does it support the same conclusion as macro F1?
3. Check that the model artifact exists. Why might a marker care that the artifact is attached to the run?

## Part D — make a recommendation (15 minutes)

Write 100–150 words using this structure:

> I recommend run `<run-id>` for `<purpose>`. Compared with `<comparison-run-id>`, it changed `<one configuration value>`. Its `<chosen metric>` was `<value>` versus `<value>`. The artifact `<artifact name>` shows `<observation>`. A limitation is `<limitation or next test>`.

Do not claim that the higher score is automatically the better model. Name the decision criterion you used.

## Optional extension — change the model responsibly

Modify `train_and_track.py` to try another classifier or feature transformation. Before running it, decide:

- which parameters and metrics must be logged;
- what artifact will make the result interpretable; and
- how you will distinguish this version from the baseline in the run name and tags.

Then run it, compare it with your baseline, and update your recommendation.

## Facilitator prompts

- “What could someone reproduce from this run without reading your notebook?”
- “Which metric reflects the cost of being wrong here?”
- “What did you deliberately hold constant?”
- “What would convince you that this result is not robust?”

