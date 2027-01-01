# AI from the Ground Up — Chapter 23

**Target configuration:** standard CPython 3.14.11. This folder was validated on Linux; see the dated validation record below. Original results and test logs refer to the historical configuration stated below. If requirements_reference_3.12.txt is present, it preserves the original pins; requirements.txt is the target configuration. See the collection README for setup and verification.

Artificial neurons and activation functions

Use an isolated Python 3.14.11 environment. From the extracted folder, install dependencies with `python -m pip install -r requirements.txt`. Run `python neuron_project.py`. To check the implementation, run `python -m unittest test_project.py`. See reference_run.txt and test_results.txt for recorded runs. The notebook runs the same implementation; use a Jupyter kernel from the same environment (install ipykernel if needed).

## Offline simulator
Open `neuron_simulator.html` in a browser. No network connection or server is needed. JavaScript syntax was checked; live interaction was not independently tested.

Original educational example developed for this book, using the documented public libraries and datasets identified in the chapter.

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: neuron_project.py matched its reference output exactly. Unit-test discovery ran 3 tests, all passed (see test_results.txt). The notebook chapter_23.ipynb ran top to bottom without errors. Third-party packages the code imports: NumPy; their tested versions are pinned in requirements.txt. See validation_python_3.14.11.txt for the dated history.

## Reading the results (added 1 January 2027)

- For XOR, the "errors per epoch" count mistakes made while the weights are being updated during the epoch. It settles at 4, but with the final weights [−1, 0] and bias 0 the rule gets 2 of the 4 points wrong; the final weights depend on stopping after exactly 20 epochs.
- The AND and OR solutions sit exactly on the decision boundary: for AND, input (1, 1) has z = 0, and for OR, inputs (0, 1) and (1, 0) have z = 0. They are classified correctly only because the rule uses z ≥ 0; there is no margin.
- The sigmoid's slope is at most 0.25 (at z = 0) and about 0.0066 at z = 5; this is why saturated sigmoid units learn slowly (vanishing gradients). The program defines sigmoid but does not use it in main().
