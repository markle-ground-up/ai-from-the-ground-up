# Intelligent Equipment Monitoring System (IEMS)
One growing, local, software-only project, with nine runnable snapshots. All readings and review labels are invented; review labels are invented from vibration, temperature and random noise (make_readings.py shows how), so the hand rule from Milestone 1 is a reasonable guess but not the answer, and perfect accuracy on a small split does not establish generalization. They are not real faults. No equipment control, network access, or external packages. Keep readings.csv in this root. Each milestone adds code to the previous snapshot. Run the prior snapshot, attempt the new functions yourself, then compare with the supplied checkpoint. Submit code, outputs and interpretation. The final test is reported only in milestone 9; do not tune against it. If you change the data or model after seeing test results, reserve new test data. The optional hardware activities in the textbook are separate demonstrations (not deployment of this fitted model). The local guidance lookup is not a language model or a full agent. A real equipment system needs real measurements, independent validation and domain expertise.

- 1. [Define a rule and inspect data](01_foundations/README.md) — Ch. 1–5
- 2. [Prepare and partition readings](02_data/README.md) — Ch. 6–9
- 3. [Predict temperature from load](03_regression/README.md) — Ch. 10–12
- 4. [Learn a review decision](04_classification/README.md) — Ch. 13–18
- 5. [Flag unusual prediction residuals](05_anomaly/README.md) — Ch. 19–22
- 6. [Compare one learned neuron](06_neural_comparison/README.md) — Ch. 23–28
- 7. [Retrieve guidance and route a request](07_text/README.md) — Ch. 29–34
- 8. [Connect a simulated input adapter](08_simulated_input/README.md) — Ch. 35–39
- 9. [Evaluate the integrated application](09_integration/README.md) — Ch. 40–48

## Planning and assessment
Use [CHECKPOINT_MAP.md](CHECKPOINT_MAP.md) to see which inputs, output fields and shared tests each milestone contributes. Instructors can use [INSTRUCTOR_GUIDE.md](INSTRUCTOR_GUIDE.md) to select required milestones, grade student work, and choose a fresh-data extension instead of a second project.

## Validation and deployment choice
The two candidates are fitted on training data and compared on validation rows. The neuron wins (24/24 versus 22/24), and its selection is frozen before examining the 24 test rows. The adapter uses the chosen classifier and abstains on invalid input. The final test results are 23/24 for the selected neuron and 21/24 for the threshold. These are synthetic results.

Read that selection margin honestly. The same 24 validation rows do three jobs in this project: they evaluate the regression, they calibrate the anomaly cutoff (the cutoff is the 90th percentile of the validation residuals themselves, so "2 validation alerts" is true by construction — in-sample calibration, labelled as such in the output, not a measured alert rate), and they select the neuron over the threshold. The selection margin is 2 rows: paired counts are both correct 22, neuron-only 2, threshold-only 0, neither 0, so an exact McNemar test on the 2 discordant rows gives p=0.5, and approximate 95% Wilson intervals overlap heavily (24/24: 0.862–1.000; 22/24: 0.742–0.977; on the reserved test, 23/24: 0.798–0.993 vs 21/24: 0.690–0.957). The output reports the margin, discordant counts and p-value (`review_selection`). In other words, the procedure is sound — select on validation, tie-break toward the simpler threshold, freeze, test once — but the evidence that the neuron is better is weak, and part of its advantage is built into the simulation: the review labels were generated from vibration and temperature, exactly the neuron's two inputs, while the threshold sees vibration only. A real deployment choice would need far more validation data, used for one decision at a time.

## Advanced project studies
Run `python advanced_studies.py` and `python test_advanced_studies.py` in this folder. Six tests cover guidance evaluation, synthetic latency budgeting, input validation, local artifact parity, paired validation and acceptance evidence. Record-size minimization is an additional reported study, not a separate test. The fixture includes an intentional guidance miss. See STUDENT_PROJECT_LOG.md.

Note (added 1 January 2027): each milestone folder is a complete snapshot of the code, but every milestone reads the shared ../readings.csv in this folder, so run milestones from inside the Cumulative_Project folder tree. make_readings.py regenerates only the review column of readings.csv from the stored features; the features themselves are the supplied synthetic data.

## Reading the results (added 1 January 2027)

- Milestone 6's comparison favours the neuron partly by construction: the labels depend on vibration and temperature, while the threshold baseline uses vibration only. The train/validation/test split is by reading ID (0–71, 72–95, 96–119), so any drift over the IDs would show up as a difference between the sets.
- In milestone 9, fit_threshold breaks ties by keeping the lowest of the equally good thresholds, and a missing reading is treated the same as an invalid one.
