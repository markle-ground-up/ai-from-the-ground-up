# SPDX-License-Identifier: MIT
## @file test_benchmark_interleaved.py
# @brief AI from the Ground Up - Chapter 3.
# @author Brian A. Markle
# @date 1 January 2027
# @copyright Copyright (c) 2027 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import csv
import os
import tempfile
import unittest

import numpy as np

import benchmark_interleaved as benchmark

## @brief Quick tests for the benchmark arithmetic and artefact flags.
#  These do not time large matrices; the full sweep is benchmark_interleaved.py itself.
class Tests(unittest.TestCase):
    ## @brief Test: GFLOPs arithmetic.
    def test_gflops(self):
        # 2 * 1000**3 operations in 0.5 s is 4 GFLOPs.
        self.assertAlmostEqual(benchmark.approx_gflops(1000, 0.5), 4.0)

    ## @brief Test: a speedup above the thread count is flagged.
    def test_speedup_warning(self):
        self.assertIn("artefact", benchmark.speedup_warning(2, 2.82))
        self.assertEqual(benchmark.speedup_warning(2, 1.70), "")
        self.assertEqual(benchmark.speedup_warning(1, 1.0), "")
        # Added 1 January 2027: 4 threads on 2 CPUs cannot reach 2.89x.
        self.assertIn("logical CPUs allowed", benchmark.speedup_warning(4, 2.89, allowed=2))
        self.assertEqual(benchmark.speedup_warning(4, 1.8, allowed=2), "")
        self.assertEqual(benchmark.speedup_warning(4, 2.89, allowed=4), "")

    ## @brief Widely spread rounds are flagged (added 1 January 2027).
    def test_dispersion_warning(self):
        self.assertIn("vary widely", benchmark.dispersion_warning([0.010, 0.012, 0.032]))
        self.assertEqual(benchmark.dispersion_warning([0.010, 0.011, 0.012]), "")

    ## @brief Test: interleaved timing collects every round and setting.
    def test_collect_times(self):
        rng = np.random.default_rng(0)
        a = rng.random((16, 16), dtype=np.float32)
        b = rng.random((16, 16), dtype=np.float32)
        c = np.empty_like(a)
        times, reported, results = benchmark.collect_times(
            a, b, c, (1, 2), repeats=3)
        self.assertEqual({p: len(t) for p, t in times.items()}, {1: 3, 2: 3})
        np.testing.assert_allclose(results[2], results[1],
                                   rtol=1e-5, atol=1e-5)

    ## @brief Test: a reduced run writes the documented CSV schema.
    def test_reduced_run_csv(self):
        with tempfile.TemporaryDirectory() as folder:
            output = os.path.join(folder, "results.csv")
            records = benchmark.main(
                ["--sizes", "16", "--threads", "1", "2",
                 "--repeats", "2", "--output", output])
            self.assertEqual(len(records), 2)
            with open(output, newline="") as f:
                rows = list(csv.reader(f))
            self.assertEqual(rows[0], ["n", "requested_threads",
                                       "reported_limits", "three_array_MiB",
                                       "median_ms", "min_ms", "max_ms",
                                       "speedup", "approx_GFLOPs", "notes"])
            self.assertEqual(len(rows), 3)
            # Baseline speedup is exactly 1 and min <= median <= max.
            self.assertEqual(float(rows[1][7]), 1.0)
            for row in rows[1:]:
                self.assertLessEqual(float(row[5]), float(row[4]))
                self.assertLessEqual(float(row[4]), float(row[6]))

if __name__ == "__main__":
    unittest.main()
