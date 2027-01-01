# Milestone 5: Flag unusual prediction residuals

Chapters 19–22. Run `python monitor.py` in this folder. First reproduce reference_output.json (allow small float differences); then investigate: Set an empirical residual cutoff using validation data; distinguish an alert from a fault diagnosis. Note that the cutoff is the 90th percentile of the same 24 validation residuals it is then applied to, so the validation alert count (2) is in-sample calibration — true by construction, as the output labels it — not a measured alert rate. The same validation rows are also used to evaluate the regression and, later, to select the review classifier.

Submit your changed copy, the output, and a short interpretation. Keep the original split and do not use the reserved test to choose settings. Each folder is a complete snapshot, not a dependency on the previous folder.
