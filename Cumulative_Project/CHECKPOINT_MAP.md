# IEMS checkpoint map
Brian A. Markle | Companion v5.10 | Copyright (c) 2026 Brian A. Markle. Licensed under CC BY-NC 4.0 (see LICENSE-CONTENT).

A checkpoint is a full working copy of the same local application. Each row identifies the new report field and the shared suite's relevant checks. Earlier fields and their values are retained, as test_all_snapshots verifies. Tests belong to a shared suite, not a separate nine-test suite in each folder. The table specifies the test coverage added by each capability; it does not claim that tests were independently versioned at each checkpoint.

| Milestone (anchor chapter) | Input and new report field | Retained or frozen choice | Relevant new check (in shared suite) |
|---|---|---|---|
| 1 (5) | Original 120 readings; foundation | Hand rule: vibration >= 3; not fitted | test_labels_are_not_the_hand_rule; first snapshot parity |
| 2 (9) | Readings; data | 72 train / 24 validation / 24 reserved test, disjoint IDs | test_disjoint_splits; test_invalid_data |
| 3 (12) | Training load and temperature; regression | Fitted line and training-mean baseline; validation MAE comparison | test_fitted_models_and_calibration (regression check) |
| 4 (18) | Training review labels; classification | Fitted vibration threshold 3.2; hand rule 3.0 stays fixed; majority baseline | test_fitted_models_and_calibration (threshold check) |
| 5 (22) | Validation residual magnitudes; anomaly | 90th-percentile cutoff 2.0320 | test_fitted_models_and_calibration (alert count check) |
| 6 (24) | Training vibration, temperature and labels; neuron | Training-derived scaling and two-input neuron; compare on validation | test_neuron_converged |
| 7 (34) | Human reviewer question; guidance | Local guidance collection; source matching and abstention | test_adapter_and_routing (guidance checks); advanced guidance fixture |
| 8 (38) | Valid and invalid simulated readings; review_selection and simulated_adapter | Select classifier on validation, tie favors threshold; freeze selected neuron in this run | test_adapter_and_routing (input checks); test_boolean_is_not_a_reading; test_validation_selected_adapter |
| 9 (44) | Reserved test rows; final_test | All choices fixed; no retuning using test outcomes | test_all_snapshots (final_test only here); test_validation_selected_adapter (reserved result) |

## What is being compared?

| Method | How determined | Validation | Reserved test (released in M9 only) |
|---|---|---:|---:|
| Hand rule | Vibration >= 3, predefined in M1 | 21/24 | 21/24 |
| Fitted threshold | Vibration >= 3.2, fitted on training labels | 22/24 | 21/24 |
| Neuron | Vibration and temperature, trained on training data | 24/24 | 23/24 |

The threshold gains one validation observation over the hand rule but does not gain any on the reserved test. The neuron is selected on validation, not on its test result. Scores on this small synthetic split do not establish generalization. The selection margin is 2 of 24 validation rows (discordant pairs: neuron-only 2, threshold-only 0; exact McNemar p=0.5, reported in `review_selection`), and the same 24 validation rows also evaluate the regression and calibrate the anomaly cutoff at their own 90th residual percentile — so the validation alert count is in-sample calibration, not measured performance. Treat the neuron's selection as a frozen procedural choice on weak evidence, not as proof it beats the threshold.

The final test results are already visible in the reference files for reproducibility; a learner who has inspected them and then changes the design must use a fresh reserved set for a new independent claim.

## Verification commands (from this folder)

- `python test_checkpoints.py`: nine tests, including nine snapshot comparisons in a single test.
- `python test_advanced_studies.py`: six separate tests for the extension fixtures.
- `python advanced_studies.py`: reference report; note that an intentional guidance miss is a fixture-level fail, not a failing unit test.

See INSTRUCTOR_GUIDE.md for optional course tracks.
