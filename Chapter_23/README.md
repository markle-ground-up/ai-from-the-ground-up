# AI from the Ground Up — Chapter 23

**Target configuration:** standard CPython 3.14.11. The programs, tests and notebooks in this folder were validated on Linux; see the dated validation record below. Original results and test logs refer to the historical configuration stated below. If requirements_reference_3.12.txt is present, it preserves the original pins; requirements.txt is the target configuration. See the collection README for setup and verification.

Artificial neurons and activation functions

Use an isolated Python 3.14.11 environment. From the extracted folder, install dependencies with `python -m pip install -r requirements.txt`. Run `python neuron_project.py`. To check the implementation, run `python -m unittest test_project.py`. See reference_run.txt and test_results.txt for recorded runs. The notebook runs the same implementation; use a Jupyter kernel from the same environment (install ipykernel if needed).

## Offline simulator
Open `neuron_simulator.html` in a browser. No network connection or server is needed. JavaScript syntax was checked; live interaction was not independently tested.

Original educational example developed for this book, using the documented public libraries and datasets identified in the chapter.

## Validation status (29 December 2026; rerun 30 December 2026)

This folder was run on the book target, Python 3.14.11, with the pinned packages in requirements.txt. See validation_python_3.14.11.txt for the exact results. The earlier reference files remain the record of the original Python 3.12.16 run unless the validation file says they were regenerated. The book states this result.
