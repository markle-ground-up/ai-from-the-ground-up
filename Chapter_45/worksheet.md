# 45.4 | Final evaluation: Report model comparison without overclaiming

All values are fictional teaching scenarios, not hardware or real-world performance measurements.

Compare two candidate pipelines on the same validation folds and a reserved test set used only after selecting a model. These four scores are invented validation results to illustrate the difference between the mean and fold-to-fold variation.

| Candidate | Validation macro F1 | Mean |
| --- | --- | --- |
| Pipeline A | 0.82, 0.78, 0.80, 0.84 | 0.810 |
| Pipeline B | 0.81, 0.81, 0.81, 0.81 | 0.810 |

## Worked interpretation
The mean is identical. A has a range of 0.06 while B has a range of zero in these four folds. Neither observation proves general superiority. Compare compute time, fit failures and evaluation uncertainty as well as the mean.

## Project extension
Use the original Chapter 45 mixed-data workflow. Preselect criteria and record individual fold scores for each candidate. Compare the results under fixed seeds and shared folds, then report the reserved test result only for the selected model.

## Evidence record
- Inputs and assumptions:
- Method and calculation:
- Expected result and acceptance criterion:
- Observed result, if actually measured:
- Limitations and next step:

## Check your understanding (with answer)
What is the mean if a fifth score for A is 0.70? (3.24+0.70)/5 = 0.788.
