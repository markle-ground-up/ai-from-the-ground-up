# Chapter 3 — CPU benchmark

**Target configuration:** standard CPython 3.14.11. This folder was validated on Linux (the Maker Pi sketch was also uploaded and run by the author on a Cytron Maker Pi RP2040 at 133 MHz; see the board runs section below); see the dated validation record below. Original results and test logs refer to the historical configuration stated below. If requirements_reference_3.12.txt is present, it preserves the original pins; requirements.txt is the target configuration. See the collection README for setup and verification.
Matrix multiplication with 128, 256, 512, 1024 and 2048 square matrices, requesting BLAS thread limits of 1, 2, 4 and 8.
Use Python 3.14.11. Tested Python 3.12.16, NumPy 2.3.5, threadpoolctl 3.6.0. Install using python -m pip install -r requirements.txt and run python benchmark.py, or open benchmark.ipynb in a fresh kernel.
The script checks reported BLAS limits. These are maximum configured thread counts, not evidence of active thread count, speedup, physical cores, or processor affinity. If the limit is not confirmed, report the result as uncontrolled. Record processor model, physical cores, logical processors, OS, Python/NumPy and backend; report missing fields.
The same input arrays are reused across thread settings. Allocation and warm-ups are outside timing. Results are medians of 7 runs; all results are compared against the limit-1 result plus one independently checked high-precision dot product. The 3-array footprint excludes validation copies and library overhead.
benchmark_results.csv is your output; reference_results.csv and reference_run.txt are one cloud workspace run, not target scores. No GPU, TPU, cloud account, or extra hardware required. Avoid comparing uncontrolled measurements as equivalent. If the device is slow, omit 2048 and report the omission. Repeat the whole test for comparison.

repeat_results.csv and repeat_run.txt record a second run with the same code and configuration. Timings varied considerably in the shared workspace. Console speedup is rounded to two decimal places; a printed 0.00x indicates a small positive ratio, not zero. The CSV retains full precision.

A speedup larger than the thread count cannot be a threading effect: it means the baseline measurement was slowed by frequency scaling, contention or other drift. The repeat run shows this (2.82x at 2 threads for n = 256, 2.24x at 2 threads for n = 512, 3.39x at 8 threads for n = 2048 with fewer CPUs allowed); do not quote such values as threading gains.

## Further study: interleaved timing (added 1 January 2027)

benchmark.py is the program printed in the book (Listing 3.1) and is unchanged, as are reference_run.txt and reference_results.csv, whose values appear in Section 3.9. benchmark_interleaved.py measures the same thing more carefully: thread settings are timed in rotating order over 7 rounds (median, min and max reported), so the 1-thread baseline is not always measured first while the machine drifts; a speedup above the thread count, or above the logical CPUs allowed when fewer CPUs than threads are available, is printed with a WARNING and recorded in a notes column; a setting whose rounds vary by more than 1.5 times between fastest and slowest is flagged too, because its median is not a stable estimate (both checks added or tightened 1 January 2027); limits above the logical CPUs allowed are flagged as oversubscribed; and the processor model, physical cores, allowed CPUs and any cgroup CPU quota are recorded.

    python benchmark_interleaved.py
    python benchmark_interleaved.py --sizes 128 256 512
    python -m unittest test_benchmark_interleaved -v

Your output is interleaved_results.csv. interleaved_reference_run.txt / interleaved_reference_results.csv and interleaved_repeat_run.txt / interleaved_repeat_results.csv are two runs on Python 3.14.11 (NumPy 2.3.5, threadpoolctl 3.6.0, OpenBLAS 0.3.30) on 1 January 2027 in a shared cloud workspace with only 2 logical CPUs allowed. That workspace was very noisy: several settings took about 32 ms whatever the matrix size, which points to scheduler throttling, and both runs contain many flagged artefacts (regenerated 1 January 2027 with the tightened warnings). They show what the warnings look like; they are not target scores.

## Optional Cytron Maker Pi RP2040 project
Open MakerPi_Matrix_Benchmark/README.md for the Arduino-Pico instructions, the .ino sketch and companion matrix kernel, blank measurement worksheet and host-kernel test result. The blank worksheet is for your own measurements on a physical board.

### Author's board runs
The author uploaded the sketch to a Cytron Maker Pi RP2040 and ran it twice on 30 December 2026 (Arduino-Pico 6.1.1, 133 MHz, USB only): 16/16 PASS, dual-core speedup 1.68 to 2.04. Section 3.10 of the book prints the mean of those two runs, and history/DRAFT5_VALIDATION.md records them. On 1 January 2027 the author ran the released v1.0 sketch twice more with the same core and clock; the raw serial output is in MakerPi_Matrix_Benchmark/MakerPi_board_runs_2027-01-01.txt (16/16 PASS in both runs, runs within 1.3% of each other). These are one board at one clock setting, not a prediction for other boards or compiler versions.

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: benchmark.py differed only in timing fields and machine metadata, as expected; benchmark_interleaved.py differed only in timing fields and machine metadata, as expected. Unit-test discovery ran 5 tests, all passed (see test_results.txt). The notebook benchmark.ipynb ran top to bottom without errors. Third-party packages the code imports: NumPy, threadpoolctl; their tested versions are pinned in requirements.txt. See validation_python_3.14.11.txt for the dated history.

Note (added 1 January 2027): benchmark_interleaved.py reads a CPU quota from cgroup v2 (`cpu.max`) or v1 (`cpu.cfs_quota_us`). Its physical-core count comes from /proc/cpuinfo and ignores CPU affinity and quotas, so on a container or restricted machine compare it with the 'Logical CPUs allowed' line.

## Reading the results (added 1 January 2027)

- MakerPi sketch: the multiply loops use the plain i-j-k order, which is not cache-friendly; float32 times are about 10 times the int32 times because the RP2040's Cortex-M0+ cores have no floating-point unit; the sketch waits for the Serial Monitor (`while(!Serial)`), so with no monitor open it appears to hang; and the printed header does not state the compiler optimisation level (the board log records Optimize: Small (-Os)).
