# Companion v5.5 attribution validation
30 December 2026. Based on companion v5.4 (unchanged original archive preserved).
- 143 Python source files: Doxygen-style file headers, parsed AST identical to originals.
- Four Arduino sketches + two C/C++ headers: original bytes retained after Doxygen-style comment prefix.
- Eight HTML simulators: original bytes identical after removal of inserted attribution comment; original doctype preserved.
- 46 notebooks: visible Markdown credit cell and author metadata; all original code, Markdown and output cells identical. Notebook schema parser not installed in this environment; no fresh notebook execution claimed.
- Local Linux CPython 3.12.16 full platform check: 62 programs, 45 test suites, 195 tests; no failed runs or unexpected reference output differences; Chapter 25 skipped. 58 exact, 2 environment/rounding matches, 2 expected timing differences. Both differing logs reviewed and retained in review/attribution. Comments were finalized during the run and all final executable Python ASTs compared to v5.4 afterward. This is not a new Python 3.14.11 run or Arduino compilation. Doxygen headers use standard-style tags but generated documentation was not compiled (Doxygen not installed).
- Author's revised FreeRTOS v5.4 board rerun received and documented separately: complete successful sequence and compile/upload logs in Chapter_37/FreeRTOS_Queue_RP2040/Author_Rerun_Validation.md. The new headers do not change executable C++ statements; no falsely claimed physical v5.5 run.
- Source rights, distribution license, and broader technical audit corrections remain pending.
