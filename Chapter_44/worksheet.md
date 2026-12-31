# 44.4 | Reporting: Create a capstone evidence matrix

All values are fictional teaching scenarios, not hardware or real-world performance measurements.

A project becomes assessable when requirements have explicit evidence and a responsible reviewer. Start before implementation, so criteria are not changed simply to make the result look better.

| Requirement | Evidence | Documentation |
| --- | --- | --- |
| Predict a category | Macro F1 on held-out labeled data | Record split and model |
| Reproduce the result | Independent rerun | Record versions and seed |
| Handle invalid inputs | Acceptance tests | Record expected and actual outputs |

## Worked interpretation
Suppose a team planned 12 checks, passed 10, failed one and could not run one. Report pass fraction 10/12 = 83.33%, with failures and blocked checks shown separately. Do not silently remove unavailable tests from the denominator.

## Project extension
Build a table with requirement, measurable acceptance criterion, evidence, owner and status. Explain any blocked test and whether a requirement must be revised, deferred or met through a different method.

## Evidence record
- Inputs and assumptions:
- Method and calculation:
- Expected result and acceptance criterion:
- Observed result, if actually measured:
- Limitations and next step:

## Check your understanding (with answer)
10/11 = 90.91% is the fraction of completed checks that passed, but must be labeled as such; the unrun check still exists.
