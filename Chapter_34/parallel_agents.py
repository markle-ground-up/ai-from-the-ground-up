# SPDX-License-Identifier: MIT
## @file parallel_agents.py
# @brief AI from the Ground Up - Chapter 34.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Two independent, local teaching tasks; compare sequential and parallel coordination.
Artificial wait models I/O latency, not measured model inference or equipment speed.
"""
from concurrent.futures import ThreadPoolExecutor
from statistics import median
from time import perf_counter, sleep
from equipment_agents import run

JOBS = [("predict the condition category", "M1"),
        ("predict the condition category", "M2")]
## @brief Run one coordinator job after a simulated wait.
#  @param job    Tuple (question, equipment ID).
#  @param delay  Simulated wait in seconds.
#  @return Result dict from run().
def task(job, delay):
    q, m = job
    sleep(delay)  # simulated waiting, not a real sensor or service
    return run(q, m, approved=True, budget=4)

## @brief Run all jobs one after another or in two threads.
#  @param parallel  True to use two threads.
#  @param delay     Simulated wait in seconds.
#  @return List of results in job order.
def execute(parallel=False, delay=0.10):
    if parallel:
        with ThreadPoolExecutor(max_workers=2) as pool:
            return list(pool.map(lambda j:task(j, delay), JOBS))
    return [task(j, delay) for j in JOBS]

## @brief Time serial and parallel execution, check the results match, and print the median times and speedup.
#  @param repeats  Number of timing runs.
#  @param delay    Simulated wait in seconds.
def benchmark(repeats=5, delay=0.10):
    serial_times, parallel_times = [], []
    for _ in range(repeats):
        t=perf_counter();s=execute(False,delay);serial_times.append(perf_counter()-t)
        t=perf_counter();p=execute(True,delay);parallel_times.append(perf_counter()-t)
        assert s==p  # exact results for deterministic local models
    a,b=median(serial_times),median(parallel_times)
    print("Two independent fictional jobs; artificial wait per job =", delay,"s")
    print("Median sequential seconds:",round(a,4))
    print("Median parallel seconds:",round(b,4))
    print("Observed speedup:",round(a/b,2))
    print("Outputs and traces match; no measured LLM or equipment performance.")
if __name__=="__main__":benchmark()
