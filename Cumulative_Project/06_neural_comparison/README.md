# Milestone 6: Compare one learned neuron

Chapters 23–28. Run `python monitor.py` in this folder. First reproduce reference_output.json (allow small float differences); then investigate: Train one sigmoid neuron on two standardized inputs (vibration and temperature) and compare validation accuracy with the threshold. Check convergence first: the reference training loss falls from 0.616 to 0.196 and changes by less than 1e-11 over the last 100 epochs. Then try 30 epochs, or unscaled inputs, and explain any change in accuracy. This is not a deep network.

Submit your changed copy, the output, and a short interpretation. Keep the original split and do not use the reserved test to choose settings. Each folder is a complete snapshot, not a dependency on the previous folder.
