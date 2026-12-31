# Instructor guide: scope, pace and assess IEMS
Brian A. Markle | Companion v5.10 | Copyright (c) 2026 Brian A. Markle. Licensed under CC BY-NC 4.0 (see LICENSE-CONTENT).

This suggested plan is not a mandatory syllabus. IEMS is one evolving app, not nine unrelated assignments. Each milestone may be a small deliverable or a live lab with a complete recovery checkpoint. Do not require every standalone chapter project or all six optional integration studies in a one-term course.

## Suggested minimum assessed scope for one 12-week term

| Track | Required milestones | Reference-assisted steps | One optional extension |
|---|---|---|---|
| AI programming | M1–M9; combine M7/M8 if needed | Provide starter snapshots and simple local guidance collection | Guidance exact-match evaluation or input-contract testing |
| ML/data science | M1–M6, M9 | Walk through M7–M8 using provided snapshots to maintain dependencies; no separate grade needed | Paired validation comparison or fresh-data drift/error analysis |
| Computer engineering | M1–M5, M8–M9 | Demonstrate M6–M7 using supplied snapshots before M8; preserve validation selection | Simulated latency budget, then optional independent board timing demonstration |

All routes may end with M9 using the full reference application. Do not silently remove dependencies; if a checkpoint is not assessed, demonstrate or provide it. Week 8 can be a bridge: identify which measurements lead to review, write three human reviewer questions and draft local guidance. Week 9 implements lookup, not an autonomous agent. A live language model is not needed.

## Timing and resource bridge for engineering students

Before M8, write a hypothetical data/reporting deadline and estimate the size of the input records. Use the Chapter 36 study's synthetic 100 ms budget (35 ms passes, 110 ms does not) and Chapter 39's record-size example. Measure the local software path if desired; identify the machine, measurement units, number of trials and limitations. Compare findings with the separate existing Chapter 37 RP2040 demonstration, where appropriate, without treating its different fixed integer classifier as the fitted IEMS model. Hardware is optional; no motors or physical equipment control are required. A software estimate is not a board timing, memory or power measurement.

## Proposed common grading rubric (100 points)

| Criterion | Points | Evidence |
|---|---:|---|
| Requirements and incremental implementation | 25 | Working deliverables; traceable changes from preceding checkpoints |
| Data preparation and evaluation discipline | 25 | Disjoint splits, suitable baseline, validation decisions, reserved final evaluation |
| Tests and reproducibility | 25 | Expected versus observed outputs, input handling, runnable instructions |
| Interpretation and evidence limits | 15 | Explain errors, fixture failures, synthetic vs measured results |
| Communication and independence | 10 | Project log, controlled change, rationale and demonstration |

Grade the student's own explanation and controlled experiment, not just whether copied reference outputs match. A failed or not-run criterion must be reported honestly.

## Capstone or extension, not both

For a one-term course, replace the final independent extension with a small capstone rather than requiring two projects. Give students either a newly generated synthetic dataset (distinct from the exposed reference), or approved data with permission and no sensitive records. Require a fresh, untouched reserved set and freeze choices before evaluation. For a two-term course, allow a larger independent capstone after IEMS.

## Stress and realism (optional)

Allow a declared synthetic change such as missing fields, altered noise or changed review-label prevalence, then preserve the new split and evaluate the effect separately. Explain why synthetic noise is not evidence of real sensor noise. These are extension suggestions, not completed tests.
