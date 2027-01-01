# AI from the Ground Up — Chapter 30

Original educational project; no paid service, API key or network access required after installation.

Book target: Python 3.14.11. The included reference run and unit tests were executed using Python 3.12.16. See the dated Linux validation record below; re-run for your own platform.

Extract this ZIP to a new folder. Open that folder in VS Code or PowerShell. On Windows:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe attention_project.py
.\.venv\Scripts\python.exe -m unittest -v
```

Activation is optional: the explicit interpreter path selects the virtual environment.
For Jupyter, install ipykernel in the environment and select it as the kernel. Open the included notebook in the extracted folder. Compare the results with reference_run.txt, and inspect test_results.txt.

Chapters 32–34 use authored output fixtures, deterministic retrieval and a deterministic workflow respectively; they do not run an LLM.

## Validation status (29 December 2026; rerun 30 December 2026)

This folder was run on the book target, Python 3.14.11, with the pinned packages in requirements.txt. See validation_python_3.14.11.txt for the exact results. The earlier reference files remain the record of the original Python 3.12.16 run unless the validation file says they were regenerated. The book states this result.

## Extension: projections, positions, minimal block (audit fix, issue #9)

`extension_project.py` (see `Extension.md`) makes the extension
reproducible from the companion alone: distinct Q/K/V projection
matrices, sinusoidal positional encoding, and a minimal Transformer
block (residual + layer norm + feed-forward), with hand-verifiable
shapes, a causal-mask check, and a permutation-equivariance check
showing why positions matter. Reference output:
`reference_extension_run.txt`.

    python extension_project.py
    python -m unittest discover -v
