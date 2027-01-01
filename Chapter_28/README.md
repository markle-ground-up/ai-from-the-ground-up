# AI from the Ground Up — Chapter 28

**Target configuration:** standard CPython 3.14.11. This folder was validated on Linux; see the dated validation record below. Original results and test logs refer to the historical configuration stated below. If requirements_reference_3.12.txt is present, it preserves the original pins; requirements.txt is the target configuration. See the collection README for setup and verification.

Reinforcement learning

Use an isolated Python 3.14.11 environment. From the extracted folder, install dependencies with `python -m pip install -r requirements.txt`. Run `python grid_project.py`. To check the implementation, run `python -m unittest test_project.py`. See reference_run.txt and test_results.txt for recorded runs. The notebook runs the same implementation; use a Jupyter kernel from the same environment (install ipykernel if needed).

## Offline simulator
Open `gridworld_simulator.html` in a browser. No network connection or server is needed. JavaScript syntax was checked; live interaction was not independently tested.

Original educational example developed for this book, using the documented public libraries and datasets identified in the chapter.

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: grid_project.py matched its reference output exactly. Unit-test discovery ran 3 tests, all passed (see test_results.txt). The notebook chapter_28.ipynb ran top to bottom without errors. Third-party packages the code imports: NumPy; their tested versions are pinned in requirements.txt. See validation_python_3.14.11.txt for the dated history.

## Reading the results (added 1 January 2027)

- Running grid_project.py rewrites these tracked files with freshly computed values: grid_results.npz. Treat them as outputs, not inputs.
- Value iteration on the same 14 open cells gives the optimal discounted value of the start as about 0.593; compare it with the learned Q-values. With a constant learning rate of 0.2, Q-learning keeps fluctuating rather than converging exactly.
- The results come from one seed and one start cell; another seed may learn a different route.
