# 42.4 | Review policy: Evaluate robustness with ordinary measurement variation

All values are fictional teaching scenarios, not hardware or real-world performance measurements.

An evaluation should report performance both when inputs match the training setting and when routine measurement conditions change. Examine a fixed model on independent fictional records under normal variation, without constructing harmful inputs.

| Scenario | Result | Metric |
| --- | --- | --- |
| Reference conditions | 18/20 | 90% |
| Routine calibration variation | 16/20 | 80% |
| Review policy | 14 decided; 13 correct | 92.86% decided accuracy |

## Worked interpretation
Under the review policy, coverage is 14/20 = 70%. Decided accuracy is 13/14 = 92.86%; one decided result is incorrect and six cases require review. Reporting only decided accuracy hides the cost of abstention.

## Project extension
Compare accuracy and coverage on invented calibration scenarios using the same fixed model. Document the conditions and specify a human review process. Do not treat label agreement as proof of protection against real adversarial activity.

## Evidence record
- Inputs and assumptions:
- Method and calculation:
- Expected result and acceptance criterion:
- Observed result, if actually measured:
- Limitations and next step:

## Check your understanding (with answer)
If 18 of 20 records receive decisions, coverage is 90%; it does not reveal how many decisions are correct.

## Evasion budget and model protection (fictional toy model)
- Run `adversarial_project.py`. At which perturbation budget does the
  first fictional point flip, and why does a larger budget flip more?
  How is this worst-case choice different from a prespecified
  calibration offset?
- Which protection stops a replaced model artifact, which stops an
  unauthorized user, and which bounds repeated probing? (Checksum,
  access control, rate limit -- match each to its threat.)
- Extend the offset sweep to +6: why does coverage rise while decided
  accuracy falls, and what monitoring would catch that in practice?
