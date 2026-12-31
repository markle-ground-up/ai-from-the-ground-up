# AI from the Ground Up — Chapter 47

Original educational project; no network access, paid service or API key required. All data are fictional.

Book target: Python 3.14.11. Reference runs and unit tests were executed on Python 3.12.16. See the dated Linux validation record below; confirm your intended platform before publication.

Extract the ZIP into its own folder. Open PowerShell or VS Code in that folder:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe embedded_project.py
.\.venv\Scripts\python.exe -m unittest -v
```

Activation is optional when using the explicit interpreter path. For Jupyter, install ipykernel into your environment and select the correct kernel before opening the companion notebook. Compare the output with reference_run.txt. 

Optional board exercise: open Embedded_Capstone/Embedded_Capstone.ino in Arduino IDE using the Earle Philhower Arduino-Pico core and correct board selection. The sketch compiles for the Cytron Maker Pi RP2040 with Arduino-Pico 6.5.0 (see Embedded_Capstone/build_check_arduino-pico_6.5.0.txt). It has run on the author’s Maker Pi RP2040 (Arduino-Pico 6.1.1, 30 December 2026), and all six outcomes (five labels and one missing-input response) matched the Python reference. Expected serial output: the version line, then the decisions 1, 0, 1, MISSING, 1, 0.

## Validation status (29 December 2026; rerun 30 December 2026)

This folder was run on the book target, Python 3.14.11, with the pinned packages in requirements.txt. See validation_python_3.14.11.txt for the exact results. The earlier reference files remain the record of the original Python 3.12.16 run unless the validation file says they were regenerated. The book states this result.

## Investigate with code (Section 47.5)

    python extension_project.py
    python -m unittest test_extension -v

Standard library only. The book's table on this section is the output in reference_extension_run.txt (Python 3.14.11, Linux, 30 December 2026). Data are synthetic or fictional.
