# Milestone 9: Evaluate the integrated application

Chapters 40–48. Run `python monitor.py` in this folder. First reproduce reference_output.json (allow small float differences); then investigate: Select the neuron using validation accuracy (24/24 vs 22/24), then freeze settings before reporting the reserved test; document failures, limitations and an independent extension. Reference test results: threshold 0.875 (the same as the hand rule), selected neuron 0.958, majority baseline 0.708. Discuss why the validation advantage of the learned threshold did not carry over.

Submit your changed copy, the output, and a short interpretation. Keep the original split and do not use the reserved test to choose settings. Each folder is a complete snapshot, not a dependency on the previous folder.
