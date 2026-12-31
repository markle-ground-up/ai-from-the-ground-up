# Companion v5.6 (Draft 5.2): validation

30 December 2026. Based on Codex's companion v5.5. The scripts that made these changes are in the source package (review/draft5_2).

## Changes
- Copyright notice "Copyright (c) 2026 Brian A. Markle. All rights reserved." and @date added to every Python, Arduino, C++ and HTML file header and to every notebook credit cell; the "no license grant" wording is replaced by the copyright notice.
- Function-level Doxygen: 677 blocks in 142 Python files (every function, method and class, including tests) and 26 in the Arduino/C++ files. Every parameter is documented, @return appears exactly where a function returns a value, and @throws records documented exceptions.
- Doxyfile added. Doxygen 1.9.8 builds HTML for all 148 source files with 0 warnings (WARN_IF_UNDOCUMENTED and WARN_NO_PARAMDOC on).
- Each sketch prints a version line first: sketch=<name> v5.6.

## Checks
- Python: the parsed program (AST) of all 142 files is identical before and after; only comments changed.
- Notebooks: all 46 validate with nbformat; only the credit cell text changed.
- check_platform.py on Linux, CPython 3.14.11: 62 programs (55 exact, 4 environment or rounding only, 3 expected differences, 0 unexpected); 45 suites, 195 tests, 0 failed, 1 skipped (Chapter 25); Cumulative_Project 8 tests pass.
- Arduino-Pico 6.1.1 compile (cytron_maker_pi_rp2040, default options): MakerPi_Matrix_Benchmark 57,392 bytes flash; TinyML_RP2040 54,568; Embedded_Capstone 54,368; FreeRTOS_Queue_RP2040 (os=freertos) 68,104. Only comments and the version line changed, so the board results stand; the version line itself has not yet been seen on the board.

## Author's FreeRTOS rerun (from Draft 5.1)
20 processed, 0 dropped, 0 mismatches at 133 MHz. The reported build size (76,760 bytes) is about 8.7 KB larger than this sketch with default options on core 6.1.1 (68,056 bytes before the version line) or 6.5.0, so a Tools menu option was probably not at its default (for example Optimize: -O3 gives 77,224 bytes). Record Tools > Optimize and the core version (Boards Manager) with the next board run.
