# TA triage guide

Use this order to keep support calm and consistent, especially near deadlines.

## First-minute checklist

1. Is the learner using the correct course environment and tracking URI?
2. Is the issue local installation, authentication, logging, artifact upload, or UI visibility?
3. Can `python smoke_test.py` create a small run?
4. Is there a current service incident or planned maintenance notice?
5. Does the learner have a run ID, command, timestamp, and exact error message?

## Common responses

| Issue | TA response |
| --- | --- |
| Package missing | Re-run the documented environment setup, then the smoke test. |
| Runs appear locally | Check that the tracking URI was exported before the Python process started. |
| Authentication failure | Direct learners to institutional sign-in; never request or receive their password/token. |
| Missing experiment/run | Verify the four course tags and supplied opaque learner/team ID. |
| Artifact upload rejected | Keep only required lightweight artifacts; do not upload raw data or large checkpoint folders. |
| Deadline outage | Point to the announced fallback; capture the incident window and do not invent a separate workaround. |

## Escalate to the platform owner when

- multiple learners cannot create runs;
- course-wide authentication fails;
- runs succeed but artifacts are unavailable;
- latency or errors rise during a deadline window; or
- access controls reveal runs across the wrong course scope.

Include the time window, affected course, anonymised error text, and one run ID if available.

