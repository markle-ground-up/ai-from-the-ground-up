// SPDX-License-Identifier: MIT
/**
 * @file benchmark_runner.h
 * @brief AI from the Ground Up - Chapter 3.
 * @author Brian A. Markle
 * @date 30 December 2026
 * @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
 * @note Original and author-adapted companion project code.
 * @note Developed and adapted for the book with AI assistance.
 * @note Project attribution; preserve third-party credits and licenses.
 * @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.
 */

#ifndef BENCHMARK_RUNNER_H
#define BENCHMARK_RUNNER_H
// Included after shared constants and matrices in the sketch.
/**
 * @brief Sort the timed trials in place and return the median.
 * @param v Array of TRIALS times in microseconds.
 * @return Median time in microseconds.
 */
uint32_t median5(uint32_t *v) {
  for (unsigned i=1; i<TRIALS; ++i) {
    uint32_t key=v[i];
    unsigned j=i;
    while (j>0 && v[j-1]>key) {
      v[j]=v[j-1];
      --j;
    }
    v[j]=key;
  }
  return v[TRIALS/2];
}

/**
 * @brief Time a matrix product on one core or split across both cores.
 * One untimed warm-up run is followed by TRIALS timed runs; each result is verified
 * outside the timed interval.
 * @tparam T Element type.
 * @param a Matrix A.
 * @param b Matrix B.
 * @param c Result matrix.
 * @param n Matrix size.
 * @param parallel true to give the second half of the rows to core 1.
 * @param flag FLOAT_FLAG for float matrices, 0 for int32.
 * @param ok Set false if any result or core handshake fails.
 * @return Median time in microseconds.
 */
template<typename T>
uint32_t timeProduct(T *a, T *b, T *c, unsigned n,
                     bool parallel, uint32_t flag, bool &ok) {
  uint32_t trials[TRIALS];
  ok = true;
  // First iteration warms up the calculation. Next five are timed.
  for (unsigned i=0; i<=TRIALS; ++i) {
    uint32_t beginUs = micros();
    if (parallel) {
      rp2040.fifo.push(flag | n);
      multiplyRows(a,b,c,n,0,n/2);
      // Stop timing only when the second core has also completed.
      if (rp2040.fifo.pop() != DONE) ok=false;
    } else {
      multiplyRows(a,b,c,n,0,n);
    }
    uint32_t elapsedUs = uint32_t(micros() - beginUs);
    if (i != 0) trials[i-1]=elapsedUs;
    // Full numerical validation is outside the timed interval.
    if (!verifyResult(c,n)) ok=false;
  }
  return median5(trials);
}

/**
 * @brief Run single-core and dual-core timings for one type and size and print a CSV row.
 * @tparam T Element type.
 * @param name Type label printed in the row.
 * @param a Matrix A.
 * @param b Matrix B.
 * @param c Result matrix.
 * @param n Matrix size.
 * @param flag FLOAT_FLAG for float matrices, 0 for int32.
 */
template<typename T>
void runCase(const char *name, T *a, T *b, T *c,
             unsigned n, uint32_t flag) {
  fillInputs(a,b,n);
  bool ok1, ok2;
  uint32_t t1=timeProduct(a,b,c,n,false,flag,ok1);
  uint32_t t2=timeProduct(a,b,c,n,true,flag,ok2);
  Serial.print(name); Serial.print(',');
  Serial.print(n); Serial.print(',');
  Serial.print(t1); Serial.print(',');
  Serial.print(t2); Serial.print(',');
  if (ok1 && ok2 && t1 && t2) Serial.print(double(t1)/t2,3);
  else Serial.print("NA");
  Serial.print(',');
  Serial.println(ok1 && ok2 ? "PASS" : "FAIL");
}

#endif
