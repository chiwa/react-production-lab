# Review severity and finding contract

Use severity for impact/urgency, and a separate evidence level for confidence. Do not
assign a severe rating solely because a scanner labels it so. Repository release gates
remain in ENGINEERING_STANDARDS.md; this rubric does not create automatic waivers.

| Severity | Decision guidance | Typical impact |
|---|---|---|
| Critical | Block affected release/change; urgent containment | Broad credential compromise, unauthenticated privileged execution, irreversible large-scale data loss |
| High | Block affected delivery until fixed or explicitly waived | Cross-branch/recipient disclosure, durable data corruption, exploitable auth bypass, broken rollback |
| Medium | Require correction in scope or a tracked reason/owner | Recoverable but material incorrect behavior, bounded availability loss, missing protection under specific preconditions |
| Low | Nonblocking unless an explicit requirement makes it a gate | Localized usability/maintainability issue with small demonstrated impact |
| Informational | Record a suggestion/question, not a defect | Unverified hypothesis or future improvement; do not count it as an established finding |

State exploit/trigger preconditions and scope. Evidence levels: reproduced runtime,
executed test, static path analysis, design review, or unverified hypothesis. A failed
control is not proved just by absence of a tool/report. Separate known defect from
missing assurance. Prefer one finding per root cause with cross-references when impacts
span correctness and security. Security findings are owned by security-review; code-review
owns correctness/regressions. One review may include both reports without duplicating IDs.

## Required finding fields

- ID/owner: C-001 for correctness or S-001 for security; stable within the review.
- Severity and evidence level, with rationale.
- File and 1-based line or exact range; for design-only gaps, cite the design location.
- Trigger/preconditions and expected versus observed behavior.
- Impact on users, data, authorization or recovery and affected requirements.
- Recommendation: the smallest practical fix or decision needed.
- Verification: regression/negative case, expected result, actual evidence or not run.
- Status/owner and related finding IDs; waiver link/expiry if applicable.

Use paths relative to the reviewed root and avoid quoting credentials or private payloads.
A no-findings result must still state scope, checks not run and residual uncertainty.
