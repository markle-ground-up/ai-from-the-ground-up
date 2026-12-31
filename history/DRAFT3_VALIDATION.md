# Companion v4: validation for the third manuscript draft

Date: 30 December 2026
Environment: Linux x86-64, CPython 3.14.11; NumPy 2.3.5, pandas 2.3.3, scikit-learn 1.8.0, Matplotlib 3.10.8, seaborn 0.13.2, threadpoolctl 3.6.0 (2 logical CPUs)

## Measured results
- Programs: 48 of 48 README programs ran with exit code 0 (the Chapter 25 three-framework benchmark, the optional local-LLM router and the environment probe were not run; see their READMEs).
- Unit tests: 160 of 160 passed (`python -m unittest discover -v` in each folder).
- Notebooks: 46 of 46 executed top to bottom with Jupyter (nbclient), no errors.
- Arduino-Pico 6.5.0 (board: Cytron Maker Pi RP2040), compile only:
  - MakerPi_Matrix_Benchmark.ino: 57,368 bytes flash, 107,120 bytes RAM
  - TinyML_RP2040.ino: 54,408 bytes flash, 8,816 bytes RAM
  - Embedded_Capstone.ino: 54,288 bytes flash, 8,816 bytes RAM
  - FreeRTOS_Queue_RP2040.ino (os=freertos): 68,016 bytes flash, 18,060 bytes RAM

## Comparison with the reference outputs
Identical except:
- Chapter 3: timings (measured; they depend on the machine).
- Chapter 6: the pandas version line (2.3.3 instead of 2.2.3).
- Chapters 21 and 27: differences in the last floating-point digits.
- Chapter 45: MLP scores (max_iter=500 leaves the MLP unconverged on purpose; the selected pipeline is unchanged).

## Simulated, not measured
Synthetic datasets, mock sensors, fictional records and mock-LLM adapters. These results show that the code runs as described; they say nothing about the performance of a real system.

## Not yet tested
- Upload, timing and serial output on a physical Maker Pi RP2040.
- Windows, macOS, VS Code, hosted notebook services and GPUs.
- Live local LLMs (Chapter 34 optional route).

## Changes in v4
- Chapter READMEs: stale "validation outstanding" and "book text should be updated" wording replaced.
- README.md: Draft 3 status and a measured / simulated / untested summary.
- CHAPTER_INDEX.md: Draft 3 title; page numbers checked against the Draft 3 PDF (unchanged).
- SECOND_DRAFT_STATUS.md renamed HISTORY_v3_STATUS.md (historical).
- MANIFEST.sha256 regenerated.
