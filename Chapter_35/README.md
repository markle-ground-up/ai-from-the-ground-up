# AI from the Ground Up — Chapter 35

Original educational project; no network access, paid service or API key required. All data are fictional.

Book target: Python 3.14.11. Reference runs and unit tests were executed on Python 3.12.16. See the dated Linux validation record below.

Extract the ZIP into its own folder. Open PowerShell or VS Code in that folder:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe iot_project.py
.\.venv\Scripts\python.exe -m unittest -v
```

Activation is optional when using the explicit interpreter path. For Jupyter, install ipykernel into your environment and select the correct kernel before opening the companion notebook. Compare the output with reference_run.txt.

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: iot_project.py matched its reference output exactly; extension_project.py matched its reference output exactly. Unit-test discovery ran 10 tests, all passed (see test_results.txt). The notebook Chapter_35_Experiment.ipynb ran top to bottom without errors. The code uses only the Python standard library. See validation_python_3.14.11.txt for the dated history.

## Malformed topic filters (added 1 January 2027)

`LocalRouter.subscribe` and the extension's retained-message store refuse a malformed filter before it is stored (a wildcard must fill a whole level, and `#` must be the last level), and `publish` refuses an empty or wildcard topic before delivering anything, so a bad filter can no longer cause a partial delivery followed by a crash. test_project.py and test_extension.py check this.

## Investigate with code (Section 35.5)

    python extension_project.py
    python -m unittest test_extension -v

Standard library only. The book's table on this section is the output in reference_extension_run.txt (Python 3.14.11, Linux, 30 December 2026). Data are synthetic or fictional.

## MQTT scope of this companion (audit fix, issue #9)

Simulated in code, with fictional data and no broker or network:
wildcard topic filters (`+` matches one level, a final `#` matches the
rest) in `iot_project.LocalRouter`; QoS 0/1/2 delivery semantics
(including the duplicate a lost QoS 1 acknowledgement causes, so
receivers must deduplicate by sequence number) and retained messages
for late subscribers in `extension_project.py`. Non-finite readings
(NaN/inf) are counted invalid by `aggregate()`, never averaged.

Not simulated: a real broker or wire protocol, sessions/clean-session,
last-will, keep-alive, authentication, or TLS. Those need a real MQTT
broker and are named here so the gap is explicit, not hidden.

Run (any platform, standard library only):

    python iot_project.py
    python extension_project.py
    python -m unittest discover -v

Note (added 1 January 2027): `#` in this simulation matches every topic, including ones that begin with `$` (such as `$SYS/...`). A real MQTT broker keeps `$` topics out of wildcard matches at the first level; that rule is left out here to keep the router small.

## Reading the results (added 1 January 2027)

- The QoS and retained-message simulations in extension_project.py are separate from LocalRouter: a late subscriber to the router receives nothing retained, and the router does not deduplicate. With QoS 1 a receiver must deduplicate, for example by sequence number.
- The simulation has no analogue-to-digital conversion, calibration drift or spikes. Readings given as strings or Decimal values count as invalid rather than raising an error. A callback that raises an exception stops later subscribers from receiving the message, and messages are only shallow-copied.
- Sampling at 40 Hz resolves a 9 Hz signal (below the 20 Hz Nyquist limit); sampling at 10 Hz aliases it. Real acquisition systems add an anti-alias filter before sampling.
