# Team workflow: one shared record without losing individual responsibility

Use one opaque course-issued team ID, for example `team-042`, as `LEARNER_ID`. This lets teammates find the same experiments without putting names, emails, or student numbers into MLflow.

## Recommended rhythm

1. **Agree on the question.** Write the hypothesis and the primary metric before running experiments.
2. **Use descriptive run names.** Examples: `baseline`, `class-weight-balanced`, `feature-set-b`.
3. **Change one thing at a time.** If you make a bundled change, state that clearly in the run name or note.
4. **Review in the UI together.** Compare parameters, metrics, and artifacts before merging code.
5. **Submit a chosen run ID.** Record why that run—not merely the last run—supports the team’s claim.

## Avoid these common problems

| Do | Avoid |
| --- | --- |
| Use `team-042` and agreed run names. | Put full names or emails in tags. |
| Log a run per experiment. | Overwrite the same output file with no run history. |
| Keep credentials in the managed environment. | Commit passwords, tokens, or copied browser cookies. |
| Log a small report or model when required. | Upload raw sensitive data or large checkpoint collections. |

## Suggested team roles for a lab

- **Driver:** runs the code and checks that the run completed.
- **Reviewer:** verifies that the comparison is fair and the metrics answer the question.
- **Reporter:** records the selected run ID and writes the evidence statement.

Rotate roles between exercises. Every member should be able to locate and explain the submitted run.

