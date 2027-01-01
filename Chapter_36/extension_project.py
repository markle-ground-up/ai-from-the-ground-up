# SPDX-License-Identifier: MIT
## @file extension_project.py
# @brief AI from the Ground Up - Chapter 36.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Chapter 36 extension: a latency distribution, not just an average (simulated, seeded)."""
import math, random

## @brief Draw one simulated remote latency (57 ms plus an exponential delay).
#  @param rng  random.Random instance.
#  @return Latency in milliseconds.
def remote_latency(rng):
    # 57 ms fixed path (acquire, inference, output, base network) + exponential queueing delay, mean 30 ms
    return 57 + -30 * math.log(1 - rng.random())

## @brief Summarize latencies against a deadline.
#  @param values    Latencies in milliseconds.
#  @param deadline  Deadline in milliseconds.
#  @return Dict of mean, median, 95th and 99th percentiles and fraction meeting the deadline.
def summarize(values, deadline):
    v = list(values); n = len(v)
    # Input checks added 1 January 2027: numbers only, finite, within float range, non-negative.
    ok = lambda x: (isinstance(x, (int, float)) and not isinstance(x, bool)
                    and (abs(x) < 1e308 if isinstance(x, int) else math.isfinite(x)))
    if n == 0 or not all(ok(x) and x >= 0 for x in v) or not ok(deadline) or deadline < 0:
        raise ValueError("summarize needs finite, non-negative latencies and a finite, non-negative deadline")
    v = sorted(float(x) for x in v)
    pct = lambda q: v[min(n - 1, math.ceil(q * n) - 1)]
    return {"mean": math.fsum(v) / n, "median": pct(0.5), "p95": pct(0.95), "p99": pct(0.99),
            "met": sum(x <= deadline for x in v) / n}

if __name__ == "__main__":
    rng = random.Random(36)
    lat = [remote_latency(rng) for _ in range(1000)]
    s = summarize(lat, 100)
    print("requests 1000 (simulated)")
    for k in ("mean", "median", "p95", "p99"):
        print(f"{k}_ms {s[k]:.1f}")
    print(f"within_100ms {100*s['met']:.1f}%")
