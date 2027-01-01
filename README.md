# AI from the Ground Up — companion material

Release 1.0 | for *AI from the Ground Up: A Project-Based Approach to Artificial Intelligence and Machine Learning* by Brian A. Markle (first edition, 2026) | 30 December 2026

## Getting the files
Click the green **Code** button above and choose **Download ZIP**, or download the zip attached to the latest release under **Releases** (v1.0 matches the first edition of the book). Extract it into a folder on your computer. The 48 Chapter folders match the book's chapters; see CHAPTER_INDEX.md.

## Licenses
Copyright (c) 2026 Brian A. Markle. The companion is released under two licenses:

| Material | License | File |
|---|---|---|
| Source code: Python programs and tests (.py), Arduino sketches (.ino), C++ headers (.h), check_platform.py, the Doxyfile, and the code cells of the notebooks | MIT License | LICENSE |
| Notebook text and figures, HTML simulators, datasets (.csv), reference outputs (.json, .txt), READMEs, guides and other documentation | Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0) | LICENSE-CONTENT |

Each code file starts with an `SPDX-License-Identifier` line naming its license. Under both licenses, anyone who reuses this material must credit Brian A. Markle. CC BY-NC 4.0 does not permit commercial use; for commercial permission, contact the author. The book itself (AI from the Ground Up: A Project-Based Approach to Artificial Intelligence and Machine Learning) is not covered by these licenses: all rights reserved.

These licenses cover material the author owns. Third-party software, libraries, datasets and other material keep their own licenses and terms (see THIRD_PARTY_NOTICES.md); nothing here re-licenses them.

## Authorship and credits
Brian A. Markle is the author and project maintainer of the book’s original and author-adapted companion project code. AI assistance is acknowledged separately. See AUTHORS.md, THIRD_PARTY_NOTICES.md and ATTRIBUTION_INVENTORY.csv. Copyright (c) 2026 Brian A. Markle. Licensed as described under Licenses below. Existing third-party credits and permissions must remain intact.

## Code documentation (Doxygen)
Every Python, Arduino and C++ source file has a Doxygen file header (@file, @brief, @author, @date, @copyright), and every function and class has a Doxygen block (@brief, @param, @return, and @throws where it applies). Python uses ## comment blocks above each def or class, so the program itself is unchanged. To build browsable HTML documentation, install Doxygen and run `doxygen Doxyfile` in this folder, then open docs/html/index.html. The Doxyfile maps .ino sketches to C++. Doxygen 1.9.8 builds it with no warnings.

## Sketch version line
Each Maker Pi RP2040 sketch prints its name and companion version first (for example `sketch=FreeRTOS_Queue_RP2040 v1.0`), so a saved serial log shows which sketch produced it. Release 1.0 changed only this line in the sketches; their code is the version that ran on the author's board.

## Start here
Extract this archive into a folder. The 48 numbered Chapter folders correspond to the textbook's chapters. Chapter 1 is a worksheet; Chapters 2–48 contain the corresponding project resources. Use each chapter README as the primary entry point. The index lists the book page where each chapter starts and folder for every chapter.

- Core projects can be approached with an ordinary computer. Hardware routes use the optional Cytron Maker Pi RP2040 and Arduino-Pico (Earle Philhower) tooling.
- The desktop runtime target is standard 64-bit CPython 3.14.11. Historical reference outputs describe their actual tested environments. RELEASE_1_0_VALIDATION.md records the release checks; earlier dated records are in history/.
- Use independent virtual environments when requirements differ, especially for PyTorch and TensorFlow. The included Chapter 25 laptop report verifies its specific benchmark, not all projects.

## Windows PowerShell example
From the relevant chapter folder:

  py -3.14 -m venv .venv
  .\.venv\Scripts\python.exe --version
  .\.venv\Scripts\python.exe -m pip install -r requirements.txt
  .\.venv\Scripts\python.exe -m pip check

Skip the installation line when no requirements file exists or when it specifies only the standard library. Follow chapter instructions for additional framework requirements. Activation is optional; explicit interpreter paths avoid execution-policy problems. For notebooks select this environment's kernel, installing ipykernel if needed.

## What is in this collection
- Chapter_01 … Chapter_48: the project resources for each chapter. Chapter 1 is a worksheet; Chapters 34–48 also include `worksheet.md` (original fictional worked scenarios, not measured outcomes) and, for Chapters 35–48, `extension_project.py` with `test_extension.py` ("Investigate with code" in the book).
- Cumulative_Project: the Intelligent Equipment Monitoring System (IEMS), nine incremental snapshots that run through the book. Open `Cumulative_Project/README.md`; instructors should also read `INSTRUCTOR_GUIDE.md` and `CHECKPOINT_MAP.md`.
- check_platform.py: runs every chapter on your computer and writes platform_check_report.csv. Create one environment from requirements-all.txt first.
- Hardware_and_Platform_Test_Plans.pdf: fill-in sheets for the Maker Pi RP2040 sketches and Windows/macOS checks.
- Doxyfile: builds the code reference with Doxygen.
- history/: dated development and validation records from the drafts of the book. They describe what was tested at the time and are kept as evidence; you do not need them to use the companion.

## Measured, simulated and untested
- Measured: program outputs, unit tests and notebook runs on Linux with CPython 3.14.11 (RELEASE_1_0_VALIDATION.md); the author's Windows 11 run of check_platform.py; all four sketches on the author's Maker Pi RP2040 (Chapters 3, 37 and 47; the Chapter 3 sketch was run again on 1 January 2027, see Chapter_03/MakerPi_Matrix_Benchmark/MakerPi_board_runs_2027-01-01.txt); Chapter 3 timings in shared cloud workspaces; the Chapter 25 laptop report.
- Simulated: synthetic datasets, mock sensors, fictional records and mock-LLM adapters. They show that the code works as described, not how a real system performs.
- Not yet tested: macOS; board timing jitter and stress; hosted notebook services; live local LLMs.

## Integrity
MANIFEST.sha256 lists a SHA-256 checksum for every file tracked in this repository except itself,
so it verifies a fresh git clone (or an archive of one): run `sha256sum -c MANIFEST.sha256` from the
repository root before running any chapter program, since several programs rewrite their output files
in place (often CSV files that look like inputs; see each chapter's README). After a run, `git status` shows
which tracked files changed and `git restore <file>` puts a file back; programs that write CSVs with Python's csv
module use CRLF line endings on every platform unless they set lineterminator, and pandas uses CRLF on Windows,
so those files can differ from the LF copies even when the values are identical (note added 1 January 2027). It does not cover untracked or ignored files (for example platform-check reports). Line
endings are normalized to LF by .gitattributes, and the checksums are of the LF form. Original
reference outputs and test logs are retained.
