# 40.4 | Security management: Turn a risk register into protective acceptance criteria

All values are fictional teaching scenarios, not hardware or real-world performance measurements.

A risk register lists possible failures and how the organization plans to reduce their impact. In this teaching example, likelihood and impact are ordinal categories from 1 to 3, not measured probabilities.

| Fictional risk | Priority | Protective requirement |
| --- | --- | --- |
| Incorrect release | 3 × 3 = 9 | Require independent approval |
| Missing record | 2 × 2 = 4 | Validate required fields |
| Unavailable report | 2 × 3 = 6 | Define recovery expectation |

## Worked interpretation
The numerical scores give a simple ordering: 9, 6, 4. Multiplication does not turn ordinal categories into a calibrated statistical model. Document the rationale for each rating and the process for reassessment.

## Project extension
Choose one fictional system and write an acceptance criterion for each protective requirement. Use documentation and local invented fixtures only; avoid external services or real system testing.

## Evidence record
- Inputs and assumptions:
- Method and calculation:
- Expected result and acceptance criterion:
- Observed result, if actually measured:
- Limitations and next step:

## Check your understanding (with answer)
If impact changes from 3 to 2 with likelihood 3, the priority becomes 6. The revised ordering needs an explanation.

## Authorization and scope worksheet (fictional targets only)
Before any security testing: only test systems you own or have explicit
written permission to test. Complete this for a fictional lab, then check
your decisions against `authorization_project.py`.

| Check | Your fictional entry |
| --- | --- |
| System owner and written permission on file? | |
| Targets named in scope (and explicitly out of scope) | |
| Actions allowed (and actions never allowed) | |
| Time window and stop/escalation contact | |
| Data handling, reporting and cleanup agreed? | |

Decide, with a reason: (a) reading logs on a named lab host inside the
window; (b) the same action on a host not named; (c) modifying records
when only reading was authorized; (d) work after the window expires.
Answers: only (a) is in scope; stop and ask the owner for the rest.
