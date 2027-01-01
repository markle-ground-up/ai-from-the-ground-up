# Companion Release 1.0: validation

These checks were run on 30 December 2026 on Linux x86-64 with CPython 3.14.11, the book's target version, and pinned packages (requirements-all.txt). Each check ran on a fresh copy of this release.

| Check | Result |
|---|---|
| check_platform.py, all chapters | 62 programs: 55 exact matches, 4 the same apart from environment lines or rounding, 3 expected differences, 0 unexpected differences. 46 unit-test suites (205 tests), 0 failed runs. Chapter 25 is skipped by design (three frameworks; see its README). |
| Cumulative project (IEMS) | test_checkpoints.py: 9 tests pass. test_advanced_studies.py: 6 tests pass. |
| Platform checker self-test | test_platform_checker.py: 9 tests pass. |
| Notebooks | All 46 notebooks executed without error (jupyter execute). |
| Code documentation | Doxygen 1.9.8 with the included Doxyfile: 0 warnings. |
| Arduino sketches | All four compile for the Cytron Maker Pi RP2040 with Arduino-Pico 6.1.1 (FreeRTOS_Queue_RP2040 with os=freertos). Flash use: MakerPi_Matrix_Benchmark 57,392 bytes; TinyML_RP2040 54,568; Embedded_Capstone 54,368; FreeRTOS_Queue_RP2040 68,104. These are the same sizes as the versions that ran on the author's board. |

## Changes in Release 1.0
- Labels: the README, chapter index, notices and chapter READMEs now refer to the first edition, not to manuscript drafts. The page numbers in CHAPTER_INDEX.md are the printed page numbers.
- Sketch version line: v5.6 changed to v1.0 in the four sketches, and the expected output in Hardware_and_Platform_Test_Plans.pdf changed to match. No other sketch code changed. One sketch comment was reworded.
- Renamed files: draft4_worksheet.md became worksheet.md (Chapters 34–48), and Second_Draft_Extension.md became Extension.md (Chapters 30, 31, 32 and 37).
- Moved files: the dated validation and status records, the attribution audit and the review scripts were moved to history/ without changes to their content.
- Program code, tests, notebooks and data: no changes.

## Not tested in this release
macOS, hosted notebook services, GPUs, live local LLMs, and board timing jitter and stress tests. The new version line has not yet been seen running on a board; only that one string changed.

MANIFEST.sha256 lists a SHA-256 checksum for every tracked file except itself and verifies a fresh git clone (regenerated 1 January 2027; the Release 1.0 manifest verified the release ZIP and reported 30 failures in a clone).
