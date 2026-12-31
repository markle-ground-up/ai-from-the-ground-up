# Companion validation report — review revision (v2)

Date: 29 December 2026. Scope: every folder in this collection. This report records what was actually run; it does not claim more.

## 1. Book target runtime
Python 3.14.11 (released 8 December 2026), 64-bit CPython on Linux x86_64, with the pinned packages from the chapter requirements files: NumPy 2.3.5, pandas 2.3.3, scikit-learn 1.8.0, Matplotlib 3.10.8, threadpoolctl 3.6.0, seaborn 0.13.2.

| Check | Result |
|---|---|
| Main programs named in the READMEs (48 programs in Chapters 2–48; Chapter 25 benchmark excluded, it needs PyTorch and TensorFlow) | All exit with code 0 |
| Unit tests (`python -m unittest discover -v`): 160 tests in 45 folders | All pass; counts match those stated in the book |
| Notebooks (46), executed top to bottom in a fresh kernel | All complete without errors |
| Output compared with reference_run.txt / expected_results.txt | Identical except: Ch. 3 timings (different computer); Ch. 6 printed pandas version; Ch. 12, 21, 27 last-digit floating-point differences; Ch. 45 MLP cross-validation scores (third decimal place, see below) |
| HTML simulators (8) | Self-contained, no external resources; JavaScript parses without errors (not interactively tested in a browser) |
| MANIFEST.sha256 (original package) | All files verified before revision |

Windows, macOS, VS Code, Colab, Kaggle and other interfaces were not tested in this review.

## 2. Newest package releases (forward-compatibility check)
Python 3.14.11 with NumPy 2.6.0, pandas 3.1.2, scikit-learn 1.10.0, Matplotlib 3.11.2 and seaborn 0.13.2: all programs run and all unit tests pass. Warnings that will matter later:

- scikit-learn 1.10 deprecates `LogisticRegression(C=...)` in favor of `alpha` (removal planned for 1.14). Affects Chapters 13 and 45 code and the text that explains C.
- Matplotlib 3.11 deprecates the `vert` argument that seaborn 0.13.2 passes to boxplot (removal planned for 3.13), and warns about `set_bad` in the heatmap. Affects Chapter 7 (warnings come from seaborn, not the companion code).

Keep the pinned versions for the book; revisit these before the next printing.

## 3. Arduino sketches (compile only)
arduino-cli 1.6.1 with the Earle Philhower Arduino-Pico board package 6.5.0, board "Cytron Maker Pi RP2040" (FQBN rp2040:rp2040:cytron_maker_pi_rp2040), all compiler warnings enabled. No warnings were reported.

| Sketch | Flash | Global RAM |
|---|---|---|
| Chapter_03/MakerPi_Matrix_Benchmark | 57,368 B | 107,120 B (40%) |
| Chapter_37/TinyML_RP2040 | 54,408 B | 8,816 B (3%) |
| Chapter_37/FreeRTOS_Queue_RP2040 (new, `os=freertos`) | 68,016 B | 18,060 B (6%) |
| Chapter_47/Embedded_Capstone | 54,288 B | 8,816 B (3%) |

The linker reports 262,144 bytes (256 KiB) of usable RAM; the RP2040's remaining 8 KiB of SRAM is in two scratch banks. Upload, serial output and timing on a physical board remain to be done.

## 4. Changes made to the companion in v2
- Chapter 10 and Chapter 12: regression metrics are converted to plain floats before printing, so the output no longer shows `np.float64(...)`. reference_run.txt was regenerated for both (same values).
- Chapter 34: Chapter_34_Experiment.ipynb now has the cell ids required by nbformat 4.5 (removes a validation warning).
- Chapter 7 test_results.txt and Chapter 45 run_warnings.txt: absolute paths of the drafting tool's runtime were replaced by `<site-packages>/`.
- Chapter 37: new FreeRTOS_Queue_RP2040 sketch (acquisition task, bounded queue, inference task, dropped-sample and mismatch counts) to match Section 37.4; README updated.
- Chapters 3, 37 and 47: README text updated: the sketches now compile; build_check_arduino-pico_6.5.0.txt added beside each sketch.
- Every chapter folder: validation_python_3.14.11.txt added; README gains a short validation-status section.
- Root README updated; MANIFEST.sha256 regenerated.

## 5. Not changed on purpose
- Chapter 45 keeps `max_iter=500` for the MLP because the chapter uses the resulting ConvergenceWarning as a teaching point. With `max_iter=5000` the fits converge, the MLP scores become 0.7676 and 0.8254, and the selected model (logistic regression, C=0.1), test macro F1 (0.8249) and confusion matrix do not change. This is suggested as an exercise.
- Chapter 25 PyTorch/TensorFlow files are unchanged; they rely on the author's laptop report.
