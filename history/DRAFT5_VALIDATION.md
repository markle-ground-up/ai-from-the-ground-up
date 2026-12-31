# Companion v5.4: validation for Draft 5

All runs 30 December 2026. "Author" means run by Brian A. Markle on his own equipment; the detailed records are in the source package (review/draft5/evidence).

## Linux, CPython 3.14.11 (pinned packages) — this release
- check_platform.py: 62 programs, 45 unit-test suites (195 tests, including the 8 cumulative-project tests); 0 failed; 1 skipped (Chapter 25, separate framework environments).
- Outputs: 55 exact; 4 the same apart from environment lines or floating-point rounding (Chapters 2, 6, 21, 27); 3 expected differences (Chapter 3 and Chapter 34 timings, Chapter 45 MLP scores); 0 unexpected.
- Cumulative_Project: nine snapshots reproduce their reference_output.json; 8 of 8 acceptance tests pass.
- Arduino-Pico 6.5.0 compile of the Draft 5 sketches for the Cytron Maker Pi RP2040:
  - MakerPi_Matrix_Benchmark: 57,320 bytes flash, 107,120 bytes RAM
  - TinyML_RP2040: 54,520 / 8,816
  - FreeRTOS_Queue_RP2040 (os=freertos): 68,088 / 18,060
  - Embedded_Capstone: 54,304 / 8,816

## Windows 11, CPython 3.14.11 (author, companion v5.2)
- check_platform.py: 62 programs and 44 suites (187 tests) ran without failure; Chapter 25 skipped. The only unexplained difference (Chapter 12) was compared by hand and is floating-point rounding of about 1e-14; the Draft 5 checker now treats such differences as tolerance matches.
- Chapter 2 run in PowerShell, as a VS Code script and as a VS Code Jupyter notebook: every printed value matched expected_results.txt; the notebook plot was checked.

## Cytron Maker Pi RP2040 board (author, Arduino-Pico 6.1.1)
- TinyML_RP2040: 14 batches, all with accumulators 48, -40, 80, 4, 4 and checksum=192000. 133 MHz: mean 6,503 us per 10,000 calculations; 200 MHz: 4,289 us.
- FreeRTOS_Queue_RP2040 (133 MHz, FreeRTOS SMP): records 0-19 in order; processed=20 dropped=0 mismatches=0.
- Embedded_Capstone: 6/6 outcomes match the Python reference.
- MakerPi_Matrix_Benchmark (133 MHz): two complete runs, 16/16 PASS; dual-core speedup 1.68-2.04.
- These runs used the serial-ready startup that is now in all four sketches. The FreeRTOS critical-section change and task-creation check were made afterwards: compiled, not yet rerun on the board.

## Not yet tested
macOS; hosted notebooks; GPUs; live local LLMs; board timing jitter, queue stress and long runs.

## Draft 5.1 follow-up: author revised FreeRTOS rerun
Author-reported run of requested revised v5.4 sketch: 133 MHz readback, 100 ms period, queue length 4, 20 correct ordered records, zero dropped, zero mismatches. Compilation 76,760 bytes flash, 17,640 bytes global RAM; 186,880-byte UF2 written successfully. Individual timings 1–2 us (near timer granularity). The earlier compiled-only statement above describes historical status before this rerun. See Chapter_37/FreeRTOS_Queue_RP2040/Author_Rerun_Validation.md for raw logs and limitations. Exact core version and source hash not separately provided.
