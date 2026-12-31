# 41.4 | Evaluation: Interpret alert precision when events are rare

All values are fictional teaching scenarios, not hardware or real-world performance measurements.

A classifier with high sensitivity and specificity can still generate mostly false alerts when the reviewed event is uncommon. For this hypothetical dataset, 10 of 1,000 invented records are events requiring review.

| Fictional population | Alert | No alert |
| --- | --- | --- |
| Actual event | 9 alerts | 1 missed |
| Actual non-event | 99 alerts | 891 not alerted |

## Worked interpretation
Recall = 9/10 = 90%; specificity = 891/990 = 90%; precision = 9/(9+99) = 8.33%. Accuracy is (9+891)/1000 = 90%. Alert precision, not accuracy alone, determines how much review is needed per correct alert.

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
