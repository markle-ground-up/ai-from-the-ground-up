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

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: attention_project.py matched its reference output exactly; extension_project.py matched its reference output exactly. Unit-test discovery ran 7 tests, all passed (see test_results.txt). The notebook Chapter_30_Experiment.ipynb ran top to bottom without errors. Third-party packages the code imports: NumPy; their tested versions are pinned in requirements.txt. See validation_python_3.14.11.txt for the dated history.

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

Note (added 1 January 2027): `attention()` is printed in the book, so it is left as printed; it does not check that the query and key widths match, so a mismatch surfaces as NumPy's own matrix-size error.

## Reading the results (added 1 January 2027)

- The feed-forward block is hand-set so that it returns relu(x) exactly (the 4 → 8 → 4 layers duplicate and then average the inputs); it shows the shapes, not learned mixing.
- With a causal mask the attention weights are asymmetric whatever the query and key weights are, because later positions are hidden; the unmasked weights show the effect of different query and key matrices.
