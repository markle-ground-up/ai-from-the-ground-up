# SPDX-License-Identifier: MIT
## @file benchmark_interleaved.py
# @brief AI from the Ground Up - Chapter 3.
# @author Brian A. Markle
# @date 1 January 2027
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Chapter 3, further study (added 1 January 2027): interleaved BLAS thread-limit timing.

benchmark.py is the program printed in the book (Listing 3.1) and is
unchanged. This version measures the same thing more carefully.

Timing method: for each matrix size the thread settings are interleaved
in rotating order over repeated rounds, so the 1-thread baseline is not
always measured first and slow drift (frequency scaling, noisy
neighbours) is shared across settings instead of being charged to the
baseline alone. A reported speedup larger than the thread count cannot
be a threading effect; the script flags it as a measurement artefact.
"""
import argparse
import csv
import os
import platform
import sys
from statistics import median
from time import perf_counter

import numpy as np
import threadpoolctl
from threadpoolctl import threadpool_info, threadpool_limits

sizes = (128, 256, 512, 1024, 2048)
thread_counts = (1, 2, 4, 8)

## @brief Read the processor model name where the OS exposes it.
#  @return Model string, or "not recorded" if unavailable.
def processor_model():
    model = platform.processor()
    if model and model not in ("x86_64", "AMD64", "arm64", "aarch64"):
        return model
    try:
        with open("/proc/cpuinfo", encoding="utf-8") as f:
            for line in f:
                if line.startswith("model name"):
                    return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return "not recorded"

## @brief Count distinct physical cores where the OS exposes them.
#  @return Physical core count, or None if unavailable.
def physical_cores():
    pairs = set()
    physical = core = None
    try:
        with open("/proc/cpuinfo", encoding="utf-8") as f:
            for line in f:
                if line.startswith("physical id"):
                    physical = line.split(":", 1)[1].strip()
                elif line.startswith("core id"):
                    core = line.split(":", 1)[1].strip()
                elif not line.strip() and physical is not None and core is not None:
                    pairs.add((physical, core))
                    physical = core = None
    except OSError:
        return None
    if physical is not None and core is not None:
        pairs.add((physical, core))
    return len(pairs) or None

## @brief Read the cgroup CPU quota, if one is set.
#  @return Quota in CPUs (float), or None if unlimited/unavailable.
def cpu_quota():
    for path in ("/sys/fs/cgroup/cpu.max",):
        try:
            with open(path, encoding="utf-8") as f:
                quota, period = f.read().split()[:2]
            if quota != "max":
                return int(quota) / int(period)
        except (OSError, ValueError):
            pass
    # cgroup v1 fallback (added 1 January 2027).
    try:
        with open("/sys/fs/cgroup/cpu/cpu.cfs_quota_us", encoding="utf-8") as f:
            quota = int(f.read())
        with open("/sys/fs/cgroup/cpu/cpu.cfs_period_us", encoding="utf-8") as f:
            period = int(f.read())
        if quota > 0 and period > 0:
            return quota / period
    except (OSError, ValueError):
        pass
    return None

## @brief Approximate floating-point rate of an n-by-n product.
#  @param n  Matrix size.
#  @param seconds  Elapsed time in seconds.
#  @return Rate in GFLOPs (2*n**3 operations).
def approx_gflops(n, seconds):
    return 2 * n**3 / seconds / 1e9

## @brief Flag a speedup that threading alone cannot explain.
#  @param threads  Requested thread limit.
#  @param speedup  Baseline time divided by this setting's time.
#  @param allowed  Logical CPUs allowed, if known (added 1 January 2027).
#  @return Warning string, or "" if the speedup is plausible.
def speedup_warning(threads, speedup, allowed=None):
    if speedup > threads:
        return ("speedup exceeds thread count: measurement artefact "
                "(baseline drift/contention), not a threading gain")
    # Added 1 January 2027: with fewer CPUs allowed than threads requested, the
    # achievable speedup is capped by the CPUs, not by the thread count.
    if allowed is not None and allowed < threads and speedup > allowed:
        return (f"speedup exceeds the {allowed} logical CPUs allowed: measurement "
                "artefact (baseline drift/contention), not a threading gain")
    return ""

## @brief Flag a setting whose timed rounds are widely spread (added 1 January 2027).
#  @param times  Timed rounds in seconds.
#  @param limit  Largest acceptable max/min ratio.
#  @return Warning text, or an empty string if the spread is acceptable.
def dispersion_warning(times, limit=1.5):
    low, high = min(times), max(times)
    if low > 0 and high / low > limit:
        return (f"rounds vary widely (max/min {high / low:.1f}): "
                "the median is not a stable estimate")
    return ""

## @brief Time one product at each thread limit, interleaved by round.
#  @param a  Left input matrix.
#  @param b  Right input matrix.
#  @param c  Output matrix, overwritten by every product.
#  @param counts  Thread limits to compare; the first is the baseline.
#  @param repeats  Timed rounds; each round times every setting once.
#  @return Dict mapping thread limit to (times, reported limits, result).
def collect_times(a, b, c, counts, repeats):
    times = {p: [] for p in counts}
    reported = {}
    results = {}
    for p in counts:  # Warm up every setting before any timing.
        with threadpool_limits(limits=p, user_api="blas"):
            reported[p] = [d["num_threads"] for d in threadpool_info()
                           if d["user_api"] == "blas"]
            np.matmul(a, b, out=c)
            np.matmul(a, b, out=c)
        results[p] = c.copy()
    for round_ in range(repeats):
        # Rotate the order each round so no setting is always first
        # (or always last) while the machine drifts.
        order = counts[round_ % len(counts):] + counts[:round_ % len(counts)]
        for p in order:
            with threadpool_limits(limits=p, user_api="blas"):
                # Untimed settling product: thread-pool wake-up and
                # spin-wait carryover from the previous setting are
                # absorbed here, not charged to the timed product.
                np.matmul(a, b, out=c)
                start = perf_counter()
                np.matmul(a, b, out=c)
                times[p].append(perf_counter() - start)
    return times, reported, results

## @brief Run the benchmark and write interleaved_results.csv.
#  @param argv  Optional argument list (sizes, threads, repeats, output).
#  @return List of result records, one tuple per size/thread setting.
def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sizes", type=int, nargs="+", default=list(sizes),
                        help="matrix sizes (default: %(default)s)")
    parser.add_argument("--threads", type=int, nargs="+",
                        default=list(thread_counts),
                        help="BLAS thread limits; first is the baseline")
    parser.add_argument("--repeats", type=int, default=7,
                        help="timed rounds per size (default: %(default)s)")
    parser.add_argument("--output", default="interleaved_results.csv",
                        help="CSV output path")
    # parse_known_args so the same code cell runs inside a notebook,
    # whose kernel passes its own arguments.
    args, _ = parser.parse_known_args(argv)
    # Checks added 1 January 2027: the first setting is the 1-thread baseline and
    # each setting must be distinct, or results would silently overwrite each other.
    if args.threads[0] != 1 or len(set(args.threads)) != len(args.threads) or min(args.threads) < 1:
        parser.error("--threads must start with 1 and list distinct positive values")
    if args.repeats < 1 or min(args.sizes) < 1:
        parser.error("--repeats and --sizes must be positive")

    allowed = (len(os.sched_getaffinity(0))
               if hasattr(os, "sched_getaffinity") else os.cpu_count())
    print("Python:", sys.version.split()[0])
    print("NumPy:", np.__version__)
    print("threadpoolctl:", threadpoolctl.__version__)
    print("System:", platform.platform())
    print("Processor:", processor_model())
    cores = physical_cores()
    print("Physical cores:", cores if cores is not None else "not recorded")
    print("Logical CPUs reported:", os.cpu_count())
    if hasattr(os, "sched_getaffinity"):
        print("Logical CPUs allowed:", allowed)
    quota = cpu_quota()
    if quota is not None:
        print("CPU quota (cgroup):", quota)
    print("Backend:", [(d["internal_api"], d["version"])
                       for d in threadpool_info()
                       if d["user_api"] == "blas"])
    for p in args.threads:
        if allowed is not None and p > allowed:
            print(f"Warning: requested limit {p} exceeds the {allowed} "
                  "logical CPUs allowed; that setting is oversubscribed "
                  "and its timing is not a scaling measurement.")

    rng = np.random.default_rng(42)
    records = []
    for n in args.sizes:
        a = rng.random((n, n), dtype=np.float32)
        b = rng.random((n, n), dtype=np.float32)
        c = np.empty_like(a)
        times, reported, results = collect_times(
            a, b, c, tuple(args.threads), args.repeats)
        baseline_p = args.threads[0]
        baseline = results[baseline_p]
        first_time = median(times[baseline_p])
        # Independent check of one entry at higher precision.
        ref = np.dot(a[0].astype(np.float64), b[:, 0].astype(np.float64))
        assert np.isclose(baseline[0, 0], ref, rtol=1e-5, atol=1e-5)
        mib = (a.nbytes + b.nbytes + c.nbytes) / 2**20
        for p in args.threads:
            np.testing.assert_allclose(results[p], baseline,
                                       rtol=1e-5, atol=1e-5)
            limits = reported[p]
            t = median(times[p])
            speedup = first_time / t
            notes = []
            if not limits or any(k != p for k in limits):
                notes.append("requested limit not confirmed; uncontrolled")
                print("Requested limit not confirmed:", p, limits)
            if allowed is not None and p > allowed:
                notes.append("requested limit exceeds logical CPUs allowed")
            warnings = [w for w in (speedup_warning(p, speedup, allowed),
                                    dispersion_warning(times[p])) if w]
            notes.extend(warnings)
            warning = "; ".join(warnings)
            records.append((n, p, str(limits), mib, t * 1000,
                            min(times[p]) * 1000, max(times[p]) * 1000,
                            speedup, approx_gflops(n, t), "; ".join(notes)))
            print(f"{n:4}  {p}  {str(limits):6}  "
                  f"{t*1000:9.3f} ms  {speedup:6.2f}x"
                  + (f"  WARNING: {warning}" if warning else ""))

    with open(args.output, "w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(("n", "requested_threads", "reported_limits",
                         "three_array_MiB", "median_ms", "min_ms", "max_ms",
                         "speedup", "approx_GFLOPs", "notes"))
        writer.writerows(records)
    return records

if __name__ == "__main__":
    main()
