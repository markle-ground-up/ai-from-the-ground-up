# 41.4 | Evaluation: Interpret alert precision when events are rare

All values are fictional teaching scenarios, not hardware or real-world performance measurements.

A classifier with high sensitivity and specificity can still generate mostly false alerts when the reviewed event is uncommon. For this hypothetical dataset, 10 of 1,000 invented records are events requiring review.

| Fictional population | Alert | No alert |
| --- | --- | --- |
| Actual event | 9 alerts | 1 missed |
| Actual non-event | 99 alerts | 891 not alerted |

## Worked interpretation
Recall = 9/10 = 90%; specificity = 891/990 = 90%; precision = 9/(9+99) = 8.33%. Accuracy is (9+891)/1000 = 90%. Alert precision, not accuracy alone, determines how much review is needed per correct alert.

Note the specificity here is 90%, while the extension program
(`extension_project.py`) uses 95% at the same 1% prevalence, which is why its
precision is higher (15.4% rather than 8.33%): fewer false alerts per
non-event. Same formula, different detector.

## Bridge from the main experiment

The selected threshold in `detection_project.py` is 3 (validation cost 3,
versus alert-all 4 and alert-none 12). On the 10-row test set it has
sensitivity 0.75 and specificity 1/3, so precision is 3/7 = 42.9% at the
test prevalence of 40%. Holding those rates fixed, precision at 1%
prevalence would be 0.75*0.01 / (0.75*0.01 + (2/3)*0.99) = about 1.1% —
roughly 1 true event per 89 alerts. Verify this by hand, then compare it
with the 8.33% above and the extension's 15.4%: what differs each time is
the detector's specificity and the prevalence, not the arithmetic.

## Project extension
Generate a confusion matrix from invented counts and compare the proportions of alerts and missed events under two documented review policies. Discuss reviewer workload without inferring a real-world incident rate.

## Evidence record
- Inputs and assumptions:
- Method and calculation:
- Expected result and acceptance criterion:
- Observed result, if actually measured:
- Limitations and next step:

## Check your understanding (with answer)
For 108 alerts and 9 actual events, 99/108 = 91.67% of alerts are false alerts in the scenario.
