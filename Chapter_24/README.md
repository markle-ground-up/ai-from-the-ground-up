# AI from the Ground Up — Chapter 24

**Target configuration:** standard CPython 3.14.11. This folder was validated on Linux; see the dated validation record below. Original results and test logs refer to the historical configuration stated below. If requirements_reference_3.12.txt is present, it preserves the original pins; requirements.txt is the target configuration. See the collection README for setup and verification.

Neural networks and backpropagation

Use an isolated Python 3.14.11 environment. From the extracted folder, install dependencies with `python -m pip install -r requirements.txt`. Run `python xor_project.py`. To check the implementation, run `python -m unittest test_project.py`. See reference_run.txt and test_results.txt for recorded runs. The notebook runs the same implementation; use a Jupyter kernel from the same environment (install ipykernel if needed).

## Offline simulator
Open `backprop_simulator.html` in a browser. No network connection or server is needed. JavaScript syntax was checked; live interaction was not independently tested.

Original educational example developed for this book, using the documented public libraries and datasets identified in the chapter.

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: xor_project.py matched its reference output exactly. Unit-test discovery ran 3 tests, all passed (see test_results.txt). The notebook chapter_24.ipynb ran top to bottom without errors. Third-party packages the code imports: NumPy, pandas; their tested versions are pinned in requirements.txt. See validation_python_3.14.11.txt for the dated history.

## Reading the results (added 1 January 2027)

- The network is trained with one seed, learning rate 0.2 and 3,000 full-batch steps on the four XOR points (each step uses all four points, so steps equal epochs). Other seeds or learning rates may train differently (a network this small can stall, and a large learning rate can diverge), and training and evaluation use the same four points, so there is no test of generalization.
- Running xor_project.py rewrites these tracked files with freshly computed values: loss_history.csv. Treat them as outputs, not inputs.
- Both weight layers are drawn with standard deviation 0.8. Xavier (Glorot) initialisation for these layer sizes (2 → 4 → 1) would use about 0.58 and 0.63; Chapter 25 uses a different scheme, and Chapter 26 uses 0.3 and 0.1. The choice matters more for deeper networks.
