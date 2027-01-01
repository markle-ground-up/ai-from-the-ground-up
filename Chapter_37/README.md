# AI from the Ground Up — Chapter 37

Original educational project; no network access, paid service or API key required. All data are fictional.

Book target: Python 3.14.11. Reference runs and unit tests were executed on Python 3.12.16. See the dated Linux validation record below.

Extract the ZIP into its own folder. Open PowerShell or VS Code in that folder:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe tiny_project.py
.\.venv\Scripts\python.exe -m unittest -v
```

Activation is optional when using the explicit interpreter path. For Jupyter, install ipykernel into your environment and select the correct kernel before opening the companion notebook. Compare the output with reference_run.txt. 

For the optional board exercise, open TinyML_RP2040/TinyML_RP2040.ino in Arduino IDE with Earle Philhower Arduino-Pico core and the correct board selected. The sketch compiles for the Cytron Maker Pi RP2040 with Arduino-Pico 6.5.0 (see TinyML_RP2040/build_check_arduino-pico_6.5.0.txt); the author later uploaded and measured the TinyML sketch at 133 MHz and 200 MHz; see ../history/DRAFT5_VALIDATION.md (standard student setting is 133 MHz). Expected accumulator values: 48, -40, 80, 4, 4. Measure batch_us on your own board; do not use a simulated value as a measurement.


## FreeRTOS extension (added in review, 29 December 2026)

FreeRTOS_Queue_RP2040/FreeRTOS_Queue_RP2040.ino separates acquisition from inference, as described in Section 37.4. An acquisition task produces one synthetic feature vector every 100 ms (vTaskDelayUntil) and places it in a bounded queue of four entries without blocking; a full queue is counted as a dropped sample, not ignored. A higher-priority inference task waits on the queue, calculates the same integer accumulator as TinyML_RP2040.ino, checks it against the expected values (48, -40, 80, 4, 4) and prints the label and the per-inference time in microseconds. After 20 samples it prints processed, dropped and mismatch counts.

In Arduino IDE select Tools > Operating System > FreeRTOS SMP before compiling (arduino-cli: --fqbn rp2040:rp2040:cytron_maker_pi_rp2040:os=freertos). The sketch compiled without warnings with Arduino-Pico 6.5.0; the author's board runs used 6.1.1, whose flash and RAM figures differ (see FreeRTOS_Queue_RP2040/build_check_arduino-pico_6.5.0.txt); the author’s original board run and reported revised-sketch rerun both returned 20 correct records, zero dropped and zero mismatches; see FreeRTOS_Queue_RP2040/Author_Rerun_Validation.md. Individual timings near timer granularity do not establish precise latency. Suggested experiments: lower the inference task priority or add a delay inside it and observe dropped samples; change the queue length; compare infer_us with batch_us/10000 from TinyML_RP2040.ino.

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: tiny_project.py matched its reference output exactly; extension_project.py matched its reference output exactly. Unit-test discovery ran 5 tests, all passed (see test_results.txt). The notebook Chapter_37_Experiment.ipynb ran top to bottom without errors. The code uses only the Python standard library. See validation_python_3.14.11.txt for the dated history.

## Investigate with code (Section 37.5)

    python extension_project.py
    python -m unittest test_extension -v

Standard library only. The book's table on this section is the output in reference_extension_run.txt (Python 3.14.11, Linux, 30 December 2026). Data are synthetic or fictional.

## Reading the results (added 1 January 2027)

- In the quantization example, four of the five test values are exact multiples of the scale, so they round-trip with no error; most real values would not. Saturation at the ends of the int8 range and negative values are not exercised.
- On the board, the TinyML sketch's batch checksum should be 192,000 (the five sample scores sum to 96, and 10,000 calculations cycle through them 2,000 times). A different checksum means the arithmetic changed.
