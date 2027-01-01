# SPDX-License-Identifier: MIT
## @file benchmark.py
# @brief AI from the Ground Up - Chapter 3.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Chapter 3: compare matrix sizes and BLAS thread limits."""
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
print("Python:", sys.version.split()[0])
print("NumPy:", np.__version__)
print("threadpoolctl:", threadpoolctl.__version__)
print("System:", platform.platform())
print("Logical CPUs reported:", os.cpu_count())
if hasattr(os, "sched_getaffinity"):
    print("Logical CPUs allowed:", len(os.sched_getaffinity(0)))
print("Backend:", [(d["internal_api"], d["version"])
                   for d in threadpool_info()
                   if d["user_api"] == "blas"])

rng = np.random.default_rng(42)
records = []
for n in sizes:
    a = rng.random((n, n), dtype=np.float32)
    b = rng.random((n, n), dtype=np.float32)
    c = np.empty_like(a)
    baseline = None
    first_time = None

    for p in thread_counts:
        with threadpool_limits(limits=p, user_api="blas"):
            pools = [d for d in threadpool_info()
                     if d["user_api"] == "blas"]
            limits = [d["num_threads"] for d in pools]
            if not limits or any(k != p for k in limits):
                print("Requested limit not confirmed:", p, limits)
            np.matmul(a, b, out=c)  # Warm up.
            elapsed = []
            for _ in range(7):
                start = perf_counter()
                np.matmul(a, b, out=c)
                elapsed.append(perf_counter() - start)

        t = median(elapsed)
        if p == 1:
            baseline = c.copy()
            first_time = t
        else:
            np.testing.assert_allclose(c, baseline, rtol=1e-5,
                                       atol=1e-5)
        # Independent check of one entry at higher precision.
        ref = np.dot(a[0].astype(np.float64), b[:, 0].astype(np.float64))
        assert np.isclose(c[0, 0], ref, rtol=1e-5, atol=1e-5)
        mib = (a.nbytes + b.nbytes + c.nbytes) / 2**20
        speedup = first_time / t
        rate = 2 * n**3 / t / 1e9
        records.append((n, p, str(limits), mib, t*1000, speedup, rate))
        print(f"{n:4}  {p}  {str(limits):6}  "
              f"{t*1000:9.3f} ms  {speedup:6.2f}x")

with open("benchmark_results.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(("n", "requested_threads", "reported_limits",
                     "three_array_MiB", "median_ms", "speedup",
                     "approx_GFLOPs"))
    writer.writerows(records)
