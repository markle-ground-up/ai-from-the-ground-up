# Milestone 8: Connect a simulated input adapter

Chapters 35–39. Run `python monitor.py` in this folder. First reproduce reference_output.json (allow small float differences); then investigate: Use validation accuracy to select the review classifier (ties favor the threshold), then freeze it. Pass valid and missing inputs through the selected model; no physical sensor or actuator is used. The selection margin is only 2 of 24 validation rows (neuron-only discordant rows 2, threshold-only 0, exact McNemar p=0.5 — see `review_selection` in the output), and those same rows already evaluated the regression and calibrated the anomaly cutoff, so treat the choice as a frozen procedural decision on weak evidence.

Submit your changed copy, the output, and a short interpretation. Keep the original split and do not use the reserved test to choose settings. Each folder is a complete snapshot, not a dependency on the previous folder.

Engineering track: see INSTRUCTOR_GUIDE.md for the separate synthetic latency and record-size exercises and optional RP2040 demonstration. Do not treat the unrelated board classifier as a deployment benchmark of IEMS.
