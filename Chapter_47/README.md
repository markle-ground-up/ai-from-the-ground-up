# AI from the Ground Up — Chapter 47

Original educational project; no network access, paid service or API key required. All data are fictional.

Book target: Python 3.14.11. Reference runs and unit tests were executed on Python 3.12.16. See the dated Linux validation record below.

Extract the ZIP into its own folder. Open PowerShell or VS Code in that folder:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe embedded_project.py
.\.venv\Scripts\python.exe -m unittest -v
```

Activation is optional when using the explicit interpreter path. For Jupyter, install ipykernel into your environment and select the correct kernel before opening the companion notebook. Compare the output with reference_run.txt. 

Optional board exercise: open Embedded_Capstone/Embedded_Capstone.ino in Arduino IDE using the Earle Philhower Arduino-Pico core and correct board selection. The sketch compiles for the Cytron Maker Pi RP2040 with Arduino-Pico 6.5.0 (see Embedded_Capstone/build_check_arduino-pico_6.5.0.txt). It has run on the author’s Maker Pi RP2040 (Arduino-Pico 6.1.1, 30 December 2026), and all six outcomes (five labels and one missing-input response) matched the Python reference. Expected serial output: the version line, then the decisions 1, 0, 1, MISSING, 1, 0.

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: embedded_project.py matched its reference output exactly; extension_project.py matched its reference output exactly. Unit-test discovery ran 4 tests, all passed (see test_results.txt). The notebook Chapter_47_Experiment.ipynb ran top to bottom without errors. The code uses only the Python standard library. See validation_python_3.14.11.txt for the dated history.

## Investigate with code (Section 47.5)

    python extension_project.py
    python -m unittest test_extension -v

Standard library only. The book's table on this section is the output in reference_extension_run.txt (Python 3.14.11, Linux, 30 December 2026). Data are synthetic or fictional.

## Reading the results (added 1 January 2027)

- The six authored samples (scores 48, −40, 80, missing, 4 and −64) do not include scores of −1, 0 or +1 at the decision boundary, or int8 extremes; add them when testing. A reading is treated as missing only when the whole row is flagged.
- The integer weights (12, −4, −32) are given directly, without the floating-point model, scale or allowed error they would come from after quantisation. The extension shows the worst-case accumulator range (−2,076 to 2,004) needs at least int16; the sketch uses int32.
